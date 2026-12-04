import json, urllib.request, urllib.parse
from pathlib import Path

OUT = Path("sources/hs2583/witnesses")
OUT.mkdir(parents=True, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0"}

# 1. Download pages 110, 111, 112 of bub_gb_P1vnVj4pZv8C via Archive.org IIIF
for p in [110, 111, 112]:
    dest = OUT / f"peraldus_1674_p{p}.jpg"
    if not dest.exists():
        url = f"https://iiif.archive.org/iiif/bub_gb_P1vnVj4pZv8C${p}/full/1800,/0/default.jpg"
        req = urllib.request.Request(url, headers=HEADERS)
        dest.write_bytes(urllib.request.urlopen(req, timeout=60).read())
        print(f"Downloaded {dest.name} ({dest.stat().st_size} bytes)")

# 2. Search bub_gb_P1vnVj4pZv8C for OCR-tolerant terms from F-0qke c1, c4, c16
ident = "bub_gb_P1vnVj4pZv8C"
meta = json.loads(urllib.request.urlopen(
    urllib.request.Request(f"https://archive.org/metadata/{ident}", headers=HEADERS), timeout=30
).read().decode("utf-8"))
server = meta.get("d1") or meta.get("server")
path = meta.get("dir")

for q in ['"prandium"', '"aquila"', '"solitudinis"', '"Angelis suis"', '"cibus viatorum"', '"honorum magnitudo"']:
    s_url = f"https://{server}/fulltext/inside.php?" + urllib.parse.urlencode({
        "item_id": ident, "doc": ident, "path": path, "q": q
    })
    res = json.loads(urllib.request.urlopen(urllib.request.Request(s_url, headers=HEADERS), timeout=30).read().decode("utf-8"))
    matches = res.get("matches", [])
    print(f"\n=== query={q} ({len(matches)} matches) ===")
    for m in matches[:4]:
        page = m.get("par", [{}])[0].get("page") if m.get("par") else "?"
        print(f"  p.{page}: {m.get('text', '')[:250]}")
