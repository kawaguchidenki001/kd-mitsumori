# -*- coding: utf-8 -*-
"""黒田様邸エコキュート取替電気工事（株式会社廣瀬住建 御中）R8.12.17
   Kの指示：工事名 黒田様邸エコキュート取替電気工事、1式 30,000円（税抜）、宛名 株式会社廣瀬住建。
   明細は工事費1行のみ（雑費・法定福利費・諸経費は入れない）。
"""
import json, base64

rows = [{"name": "エコキュート取替電気工事", "spec": "", "qty": 1, "unit": "式", "price": 30_000, "note": "Kの指示 1式 30,000"}]
TOTAL = sum(r["qty"] * r["price"] for r in rows)

data = {"header": {"name": "黒田様邸エコキュート取替電気工事", "client": "株式会社廣瀬住建", "honorific": "御中",
                   "date": "2026-12-17", "staff": "河口", "no": ""},
        "place": "", "validity": "発行日より1ヶ月", "remarks": "", "notes": [],
        "taxMode": "ex", "taxRate": 10, "rows": rows}
root = "/home/user/kd-mitsumori"
fname = "廣瀬住建_黒田様邸エコキュート取替電気工事"; qname = "kuroda-ecocute"
json.dump(data, open(f"{root}/見積/見積_{fname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(data, open(f"{root}/q/{qname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
url = "https://kd-mitsumori.pages.dev/#import=" + base64.urlsafe_b64encode(payload.encode()).decode().rstrip("=")
open(f"{root}/見積/取込リンク_{fname}.txt", "w").write(url + f"\nhttps://kd-mitsumori.pages.dev/#q={qname}\n")
print(f"計（税抜）{TOTAL:,}")
