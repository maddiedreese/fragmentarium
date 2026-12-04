import json, urllib.request
from pathlib import Path

OUT = Path("sources/hs2583")
IMG_DIR = OUT / "images"
HEADERS = {"User-Agent": "Mozilla/5.0"}

# 1. Fetch Aquinas Super Ioannem ch. 7-12
aq = OUT / "aquinas_cih07.html"
if not aq.exists():
    req = urllib.request.Request("https://www.corpusthomisticum.org/cih07.html", headers=HEADERS)
    aq.write_bytes(urllib.request.urlopen(req, timeout=60).read())
txt = aq.read_text(errors="ignore")
idx = txt.find("Ego sum pastor bonus")
print("Aquinas John 10:11 pos:", idx)
idx14 = txt.find("cognoscunt me meae")
print("Aquinas John 10:14 pos:", idx14)
if idx14 > 0:
    import re
    clean = re.sub(r"<[^>]+>", " ", txt[idx14-200:idx14+2500])
    clean = re.sub(r"\s+", " ", clean)
    print(clean[:2000])

# 2. Download extra canvases of F-0qke to find rubrics / titles
summary = json.loads((OUT / "manifests_summary.json").read_text())
f0qke = [s for s in summary if s["fid"] == "F-0qke"][0]
for ci in [4, 10, 16, 24]:
    c = f0qke["canvases"][ci]
    dest = IMG_DIR / f"F-0qke_c{ci}.jpg"
    if not dest.exists():
        url = f"{c['service']}/full/1800,/0/default.jpg"
        req = urllib.request.Request(url, headers=HEADERS)
        dest.write_bytes(urllib.request.urlopen(req, timeout=60).read())
        print(f"Downloaded {dest.name}")
