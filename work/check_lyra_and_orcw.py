import json, urllib.request
from pathlib import Path

OUT = Path("sources/hs2583")
IMG = OUT / "images"
WIT = OUT / "witnesses"
WIT.mkdir(parents=True, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0"}

# 1. Find biggest canvases in F-orcw
m = json.loads((OUT / "F-orcw-manifest.json").read_text())
canvases = m["sequences"][0]["canvases"]
sized = []
for i, c in enumerate(canvases):
    w, h = c.get("width", 0), c.get("height", 0)
    svc = c["images"][0]["resource"]["service"]["@id"]
    sized.append((w * h, i, c.get("label", ""), w, h, svc))
sized.sort(reverse=True)
print("Top 6 largest canvases in F-orcw:")
for area, i, lbl, w, h, svc in sized[:6]:
    print(f"  c{i} ({lbl}): {w}x{h}")

# Download top 2 largest F-orcw canvases
for area, i, lbl, w, h, svc in sized[:2]:
    dest = IMG / f"F-orcw_c{i}.jpg"
    if not dest.exists():
        url = f"{svc}/full/2400,/0/default.jpg"
        dest.write_bytes(urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=60).read())
        print(f"  Downloaded {dest.name}")

# 2. Check MDZ bsb00061199 (Nicholas of Lyra Postilla litteralis)
try:
    lurl = "https://api.digitale-sammlungen.de/iiif/presentation/v2/bsb00061199/manifest"
    lm = json.loads(urllib.request.urlopen(urllib.request.Request(lurl, headers=HEADERS), timeout=60).read().decode("utf-8"))
    (OUT / "bsb00061199_manifest.json").write_text(json.dumps(lm))
    print("Lyra bsb00061199:", lm.get("label"), "| canvases:", len(lm["sequences"][0]["canvases"]))
except Exception as e:
    print("ERR Lyra:", e)
