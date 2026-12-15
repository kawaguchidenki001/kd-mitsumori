# -*- coding: utf-8 -*-
"""ワタキュウビル給湯器電源工事（有限会社廣瀬工務店 御中）R8.12.15
   Kの指示：宛名 有限会社廣瀬工務店、工事名 ワタキュウビル給湯器電源工事、工事費 1式 15,000円（税抜）。
   明細は工事費1行のみ（雑費・法定福利費・諸経費は入れない）。
   R8.12.15 Kの指示「税込みにして」：表示を税込（taxMode in、15,000＋消費税1,500＝16,500）に。
"""
import json, base64

rows = [{"name": "給湯器電源工事", "spec": "", "qty": 1, "unit": "式", "price": 15_000, "note": "Kの指示 1式 15,000"}]
TOTAL = sum(r["qty"] * r["price"] for r in rows)

data = {"header": {"name": "ワタキュウビル給湯器電源工事", "client": "有限会社廣瀬工務店", "honorific": "御中",
                   "date": "2026-12-15", "staff": "河口", "no": ""},
        "place": "", "validity": "発行日より1ヶ月", "remarks": "", "notes": [],
        "taxMode": "in", "taxRate": 10, "rows": rows}
root = "/home/user/kd-mitsumori"
fname = "廣瀬工務店_ワタキュウビル給湯器電源工事"; qname = "watakyu-kyutoki-dengen"
json.dump(data, open(f"{root}/見積/見積_{fname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(data, open(f"{root}/q/{qname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
url = "https://kd-mitsumori.pages.dev/#import=" + base64.urlsafe_b64encode(payload.encode()).decode().rstrip("=")
open(f"{root}/見積/取込リンク_{fname}.txt", "w").write(url + f"\nhttps://kd-mitsumori.pages.dev/#q={qname}\n")
print(f"計（税抜）{TOTAL:,}")
