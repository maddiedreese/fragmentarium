import json, urllib.request, urllib.parse

HEADERS = {"User-Agent": "Mozilla/5.0"}

def search_ia_fulltext(query: str, limit: int = 8):
    url = "https://archive.org/services/search/beta/page_production/?" + urllib.parse.urlencode({
        "service_backend": "fts",
        "user_query": query,
        "hits_per_page": limit,
        "page": 1,
    })
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    hits = data.get("response", {}).get("body", {}).get("hits", {}).get("hits", [])
    total = data.get("response", {}).get("body", {}).get("hits", {}).get("total", 0)
    print(f"\n=== QUERY: {query} (total: {total}) ===")
    for h in hits[:limit]:
        f = h.get("fields", {})
        hl = h.get("highlight", {})
        title = f.get("title", ["?"])[0] if isinstance(f.get("title"), list) else f.get("title", "?")
        creator = f.get("creator", [""])[0] if isinstance(f.get("creator"), list) else f.get("creator", "")
        ident = f.get("identifier", "?")
        snip = " ... ".join(hl.get("text", [])[:2])
        print(f"  [{ident}] {title} | {creator}")
        if snip:
            print(f"    {snip[:280]}")

queries = [
    # F-516x (John 10 commentary)
    '"cognosco oves meas" "diligo" "sicut novit me pater" "Augustinus"',
    '"subdit" "sicut novit me pater" "exponit Augustinus"',
    '"sicut novit me pater" "animam meam pono" "exponit Augustinus"',
    '"oves non audierunt" "ostium" "pastor bonus" "Augustinus"',
    # F-01ku / F-8epz (073/074/078/084 cluster)
    '"rivi a fonte emanantes" "morales"',
    '"a fonte emanantes" "intellectuales"',
    '"nemo ambigit" "lampadas" OR "lampadam"',
    # F-0qke (HS.2583/228) - check if an alphabetical distinctiones excerpts Peraldus
    '"altitudo loci" "via lubrica" "foveae"',
    '"occasio cadendi" "altitudo loci"',
]

for q in queries:
    try:
        search_ia_fulltext(q)
    except Exception as e:
        print(f"ERROR for {q}: {e}")
