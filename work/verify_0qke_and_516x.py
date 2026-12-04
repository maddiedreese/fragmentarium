import json, urllib.request, urllib.parse

HEADERS = {"User-Agent": "Mozilla/5.0"}

def search_inside(ident: str, query: str):
    # First get metadata to find server and dir
    meta_url = f"https://archive.org/metadata/{ident}"
    req = urllib.request.Request(meta_url, headers=HEADERS)
    meta = json.loads(urllib.request.urlopen(req, timeout=30).read().decode("utf-8"))
    server = meta.get("d1") or meta.get("server")
    path = meta.get("dir")
    s_url = f"https://{server}/fulltext/inside.php?" + urllib.parse.urlencode({
        "item_id": ident,
        "doc": ident,
        "path": path,
        "q": query,
    })
    req2 = urllib.request.Request(s_url, headers=HEADERS)
    res = json.loads(urllib.request.urlopen(req2, timeout=30).read().decode("utf-8"))
    matches = res.get("matches", [])
    print(f"\n=== [{ident}] query={query} ({len(matches)} matches) ===")
    for m in matches[:6]:
        page = m.get("par", [{}])[0].get("page") if m.get("par") else "?"
        print(f"  p.{page}: {m.get('text', '')[:300]}")

for q in ['"altitudo loci"', '"pedum infirmitas"', '"via lubrica"', '"foveae profunditas"', '"Videte qualem caritatem"', '"elevabitur aquila"']:
    try:
        search_inside("bwb_T5-CVF-860_2", q)
    except Exception as e:
        print(f"ERR {q}: {e}")

for q in ['"Ego sum pastor bonus"', '"sicut novit me Pater"', '"alias oves habeo"']:
    try:
        search_inside("bonaventure-peltier-11", q)
    except Exception as e:
        print(f"ERR {q}: {e}")
