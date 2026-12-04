import json, urllib.request, urllib.parse

HEADERS = {"User-Agent": "Mozilla/5.0"}

def search_inside(ident: str, query: str):
    meta = json.loads(urllib.request.urlopen(
        urllib.request.Request(f"https://archive.org/metadata/{ident}", headers=HEADERS), timeout=30
    ).read().decode("utf-8"))
    server = meta.get("d1") or meta.get("server")
    path = meta.get("dir")
    s_url = f"https://{server}/fulltext/inside.php?" + urllib.parse.urlencode({
        "item_id": ident, "doc": ident, "path": path, "q": query
    })
    res = json.loads(urllib.request.urlopen(urllib.request.Request(s_url, headers=HEADERS), timeout=30).read().decode("utf-8"))
    matches = res.get("matches", [])
    print(f"\n=== [{ident}] query={query} ({len(matches)} matches) ===")
    for m in matches[:4]:
        page = m.get("par", [{}])[0].get("page") if m.get("par") else "?"
        print(f"  p.{page}: {m.get('text', '')[:300]}")

for ident in ["bub_gb_P1vnVj4pZv8C", "bub_gb_gZ3wLSpTUsIC"]:
    for q in ['"altitudo loci"', '"pedum infirmitas"', '"via lubrica"', '"Videte qualem caritatem"', '"elevabitur aquila"', '"Cum facis prandium"']:
        try:
            search_inside(ident, q)
        except Exception as e:
            print(f"ERR [{ident}] {q}: {e}")
