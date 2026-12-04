import json
import urllib.request
from pathlib import Path
from PIL import Image

OUT = Path("sources/hs2583")
IMG_DIR = OUT / "images"
CROP_DIR = OUT / "crops"
IMG_DIR.mkdir(parents=True, exist_ok=True)
CROP_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {"User-Agent": "Mozilla/5.0"}

summary = json.loads((OUT / "manifests_summary.json").read_text())
by_fid = {s["fid"]: s for s in summary}

def download_iiif(service_url: str, width: int, dest: Path):
    if dest.exists() and dest.stat().st_size > 10000:
        return
    url = f"{service_url}/full/{width},/0/default.jpg"
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=120) as resp:
        dest.write_bytes(resp.read())

def crop_bifolium_2col(img_path: Path, prefix: str, cols_per_page=2):
    im = Image.open(img_path)
    W, H = im.size
    # Split into left page and right page
    pages = [("L", (0, 0, int(W * 0.51), H)), ("R", (int(W * 0.49), 0, W, H))]
    for side, (x0, y0, x1, y1) in pages:
        pw = x1 - x0
        ph = y1 - y0
        if cols_per_page == 2:
            # Left col and right col of this page, each split into top and bottom bands
            for col_name, (cx0, cx1) in [("a", (x0, x0 + int(pw * 0.54))), ("b", (x0 + int(pw * 0.46), x1))]:
                for band_name, (by0, by1) in [("top", (0, int(ph * 0.54))), ("bot", (int(ph * 0.46), ph))]:
                    crop = im.crop((cx0, by0, cx1, by1))
                    crop.save(CROP_DIR / f"{prefix}_{side}_{col_name}_{band_name}.jpg", quality=92)
        else:
            for band_name, (by0, by1) in [("top", (0, int(ph * 0.54))), ("bot", (int(ph * 0.46), ph))]:
                crop = im.crop((x0, by0, x1, by1))
                crop.save(CROP_DIR / f"{prefix}_{side}_{band_name}.jpg", quality=92)

# Priority 1 & 2: F-8epz (HS.2583/074), F-vui8 (HS.2583/084), F-516x (HS.2583/182)
for fid, width in [("F-8epz", 3200), ("F-vui8", 3000), ("F-516x", 3200)]:
    info = by_fid[fid]
    for c in info["canvases"]:
        idx = c["idx"]
        dest = IMG_DIR / f"{fid}_c{idx}.jpg"
        print(f"Downloading {fid} c{idx} ({c['label']})...")
        download_iiif(c["service"], width, dest)
        crop_bifolium_2col(dest, f"{fid}_c{idx}", cols_per_page=2)
        print(f"  Saved and cropped {dest.name}")

# Also download full-width overview for Priority 3: F-67w1 (c0, c2), F-orcw (c0, c6), F-0qke (c0, c1)
for fid, idxs, width in [("F-67w1", [0, 1, 2, 3], 2400), ("F-orcw", [0, 4, 6], 2400), ("F-0qke", [0, 1], 2400)]:
    info = by_fid[fid]
    for idx in idxs:
        c = info["canvases"][idx]
        dest = IMG_DIR / f"{fid}_c{idx}.jpg"
        print(f"Downloading {fid} c{idx} ({c['label']})...")
        download_iiif(c["service"], width, dest)
        print(f"  Saved {dest.name}")

print("Done!")
