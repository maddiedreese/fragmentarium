import json, urllib.request, urllib.parse

HEADERS = {"User-Agent": "Mozilla/5.0"}

# 1. Check Bonaventure on John 10:14-16 in srecardinalissbo11bona via inside.php
def check_ia_item(ident, queries):
    try:
        meta = json.loads(urllib.request.urlopen(
            urllib.request.Request(f"https://archive.org/metadata/{ident}", headers=HEADERS), timeout=30
        ).read().decode("utf-8"))
        server = meta.get("d1") or meta.get("server")
        path = meta.get("dir")
        # find djvu doc name
        doc = ident
        for f in meta.get("files", []):
            if f.get("name", "").endswith("_djvu.xml"):
                doc = f["name"].replace("_djvu.xml", "")
                break
        for q in queries:
            s_url = f"https://{server}/fulltext/inside.php?" + urllib.parse.urlencode({
                "item_id": ident, "doc": doc, "path": path, "q": q
            })
            res = json.loads(urllib.request.urlopen(urllib.request.Request(s_url, headers=HEADERS), timeout=30).read().decode("utf-8"))
            matches = res.get("matches", [])
            print(f"[{ident}] {q}: {len(matches)} matches")
            for m in matches[:3]:
                page = m.get("par", [{}])[0].get("page") if m.get("par") else "?"
                print(f"  p.{page}: {m.get('text', '')[:320]}")
    except Exception as e:
        print(f"ERR [{ident}]: {e}")

check_ia_item("srecardinalissbo11bona", ['"Ego sum pastor bonus"', '"sicut novit me Pater"'])
check_ia_item("bub_gb_l3pKAAAAcAAJ", ['"pastor bonus"', '"sicut novit"'])
check_ia_item("bub_gb_nz5MAAAAcAAJ", ['"pastor bonus"', '"sicut novit"'])
check_ia_item("bub_gb_A9fcKTIjO6sC", ['"pastor bonus"', '"sicut novit"'])
