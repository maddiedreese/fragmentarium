import json
import os
import urllib.request
from pathlib import Path

OUT_DIR = Path("sources/hs2583")
OUT_DIR.mkdir(parents=True, exist_ok=True)

FRAGMENTS = [
    ("F-01ku", "HS.2583/073"),
    ("F-8epz", "HS.2583/074"),
    ("F-jnvq", "HS.2583/078"),
    ("F-vui8", "HS.2583/084"),
    ("F-516x", "HS.2583/182"),
    ("F-67w1", "HS.2583/070"),
    ("F-orcw", "HS.2583/162"),
    ("F-0qke", "HS.2583/228"),
]

HEADERS = {"User-Agent": "Mozilla/5.0"}

def fetch_url(url: str) -> bytes:
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read()

summary = []
for fid, shelf in FRAGMENTS:
    mpath = OUT_DIR / f"{fid}-manifest.json"
    if not mpath.exists():
        url = f"https://fragmentarium.ms/metadata/iiif/{fid}/manifest.json"
        try:
            data = fetch_url(url)
            mpath.write_bytes(data)
        except Exception as e:
            print(f"ERROR fetching {fid} ({shelf}) from {url}: {e}")
            continue
    manifest = json.loads(mpath.read_text())
    label = manifest.get("label", "")
    desc = manifest.get("description", "")
    meta = {m.get("label"): m.get("value") for m in manifest.get("metadata", []) if isinstance(m, dict)}
    canvases = []
    for seq in manifest.get("sequences", []):
        for i, c in enumerate(seq.get("canvases", [])):
            svc = None
            for img in c.get("images", []):
                res = img.get("resource", {})
                s = res.get("service", {})
                if isinstance(s, dict) and s.get("@id"):
                    svc = s["@id"]
                elif isinstance(s, list) and s and isinstance(s[0], dict):
                    svc = s[0].get("@id")
            canvases.append({
                "idx": i,
                "label": c.get("label", ""),
                "width": c.get("width"),
                "height": c.get("height"),
                "service": svc,
            })
    summary.append({
        "fid": fid,
        "shelf": shelf,
        "label": label,
        "description": desc,
        "num_canvases": len(canvases),
        "canvases": canvases,
        "metadata": meta,
    })
    print(f"{fid} ({shelf}): {len(canvases)} canvases | {label}")
    for k in ["Date", "Support", "Dimensions", "Script", "Decoration", "Content", "Summary", "Title"]:
        if k in meta:
            print(f"   {k}: {meta[k]}")
    if desc:
        print(f"   desc: {str(desc)[:200]}")

(OUT_DIR / "manifests_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False))
print("Saved manifests_summary.json")
