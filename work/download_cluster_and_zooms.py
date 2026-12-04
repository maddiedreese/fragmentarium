import base64
import json
import urllib.request
from pathlib import Path
from PIL import Image, ImageOps, ImageEnhance

OUT = Path("sources/hs2583")
IMG_DIR = OUT / "images"
CROP_DIR = OUT / "crops"
IMG_DIR.mkdir(parents=True, exist_ok=True)
CROP_DIR.mkdir(parents=True, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0"}

def b64_token(key: str, rep_id: str) -> str:
    obj = {
        "region": "eu-central-1",
        "bucket": "eu-st01.ext.exlibrisgroup.com",
        "key": key,
        "rep_id": rep_id,
        "instance": "eu06",
        "institution": "32RUG_INST",
        "width": None,
        "height": None,
        "wmKey": None,
        "wmWidth": None,
        "wmHeight": None,
        "wmPosition": None,
        "wmRepeat": False,
    }
    raw = json.dumps(obj, separators=(",", ":")).encode("utf-8")
    return urllib.parse.quote(base64.b64encode(raw).decode("ascii"), safe="")

import urllib.parse

CLUSTER_EXTRA = [
    ("F-01ku", 0, "32RUG_INST/storage/alma/27/BF/3B/33/38/C7/04/A9/4A/FC/60/A7/5A/FA/09/5E/910001113082_2023_0001_MA.jpg", "12276514530009161"),
    ("F-01ku", 1, "32RUG_INST/storage/alma/27/BF/3B/33/38/C7/04/A9/4A/FC/60/A7/5A/FA/09/5E/910001113082_2023_0002_MA.jpg", "12276514530009161"),
    ("F-jnvq", 0, "32RUG_INST/storage/alma/79/5C/68/41/1B/D5/0E/E5/71/75/4B/C7/18/7A/FB/DD/910001113087_2023_0001_MA.jpg", "12276576690009161"),
    ("F-jnvq", 1, "32RUG_INST/storage/alma/79/5C/68/41/1B/D5/0E/E5/71/75/4B/C7/18/7A/FB/DD/910001113087_2023_0002_MA.jpg", "12276576690009161"),
]

for fid, idx, key, rep_id in CLUSTER_EXTRA:
    dest = IMG_DIR / f"{fid}_c{idx}.jpg"
    if not dest.exists() or dest.stat().st_size < 10000:
        tok = b64_token(key, rep_id)
        url = f"https://eu-img02.ext.exlibrisgroup.com/iiif/2/{tok}/full/2400,/0/default.jpg"
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=120) as resp:
                dest.write_bytes(resp.read())
            print(f"Downloaded {dest.name} ({dest.stat().st_size} bytes)")
        except Exception as e:
            print(f"ERROR downloading {dest.name}: {e}")

# Create high-contrast tight crops for F-516x (fol. [2]r col a & b, fol. [1]r col a)
def save_enhanced(im, box, out_path):
    c = im.crop(box)
    c = ImageOps.autocontrast(c, cutoff=1)
    c = ImageEnhance.Contrast(c).enhance(1.35)
    c = ImageEnhance.Sharpness(c).enhance(1.4)
    c.save(out_path, quality=92)

im516_c1 = Image.open(IMG_DIR / "F-516x_c1.jpg")
W, H = im516_c1.size
# Right page (fol. [2]r), col a (lines 1-25) and col b (lines 1-25)
save_enhanced(im516_c1, (int(W*0.54), int(H*0.06), int(W*0.76), int(H*0.50)), CROP_DIR / "F-516x_c1_2r_a_zoom1.jpg")
save_enhanced(im516_c1, (int(W*0.54), int(H*0.46), int(W*0.76), int(H*0.92)), CROP_DIR / "F-516x_c1_2r_a_zoom2.jpg")
save_enhanced(im516_c1, (int(W*0.74), int(H*0.06), int(W*0.96), int(H*0.50)), CROP_DIR / "F-516x_c1_2r_b_zoom1.jpg")
save_enhanced(im516_c1, (int(W*0.06), int(H*0.06), int(W*0.28), int(H*0.50)), CROP_DIR / "F-516x_c1_1v_a_zoom1.jpg")

im516_c0 = Image.open(IMG_DIR / "F-516x_c0.jpg")
W0, H0 = im516_c0.size
save_enhanced(im516_c0, (int(W0*0.08), int(H0*0.06), int(W0*0.30), int(H0*0.50)), CROP_DIR / "F-516x_c0_2v_a_zoom1.jpg")
save_enhanced(im516_c0, (int(W0*0.54), int(H0*0.06), int(W0*0.76), int(H0*0.50)), CROP_DIR / "F-516x_c0_1r_a_zoom1.jpg")

# Also crop F-67w1 c2 (fol. [2]r, tall 4172x6484), F-0qke c0, F-orcw c6
for fid, idx in [("F-67w1", 2), ("F-0qke", 0), ("F-0qke", 1), ("F-orcw", 6)]:
    p = IMG_DIR / f"{fid}_c{idx}.jpg"
    if p.exists():
        im = Image.open(p)
        w, h = im.size
        save_enhanced(im, (0, 0, int(w*0.55), int(h*0.52)), CROP_DIR / f"{fid}_c{idx}_a_top.jpg")
        save_enhanced(im, (int(w*0.45), 0, w, int(h*0.52)), CROP_DIR / f"{fid}_c{idx}_b_top.jpg")

# Crop F-01ku and F-jnvq if downloaded
for fid in ["F-01ku", "F-jnvq"]:
    for idx in [0, 1]:
        p = IMG_DIR / f"{fid}_c{idx}.jpg"
        if p.exists() and p.stat().st_size > 10000:
            im = Image.open(p)
            w, h = im.size
            save_enhanced(im, (0, 0, int(w*0.55), int(h*0.52)), CROP_DIR / f"{fid}_c{idx}_a_top.jpg")
            save_enhanced(im, (int(w*0.45), 0, w, int(h*0.52)), CROP_DIR / f"{fid}_c{idx}_b_top.jpg")

print("All downloads and enhanced crops complete!")
