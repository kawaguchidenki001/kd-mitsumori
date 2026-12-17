# -*- coding: utf-8 -*-
"""新和自動車工業㈱新築工事　追加工事（その3）（株式会社廣瀬住建 御中）R8.12.17
   Kの指示：追加工事その3。添付（No.261206 R8.12.7 追加工事（その2）、計 980,000）を参考に。
     ホイスト幹線延長 CV8sq-3C 1式 46,000／中電申請手続費（変更）1式 10,000
   書き方：その2 と同じく 法定福利費・雑材は無し。2行なので分類は付けない。
   R8.12.17 Kの指示：諸経費は 6,000（最初は 約10% を千円切捨てで 5,000）。
"""
import json, base64, math

def jsround(x): return math.floor(x + 0.5)

rows = []
def it(name, spec, qty, unit, price, note=""):
    rows.append({"name": name, "spec": spec, "qty": qty, "unit": unit, "price": int(price), "note": note})
    return qty * int(price)

s = 0
s += it("ホイスト幹線延長", "CV8sq-3C", 1, "式", 46_000, "Kの指示 1式 46,000")
s += it("中電申請手続費（変更）", "", 1, "式", 10_000, "Kの指示 1式 10,000")
SUB = s
k_raw = jsround(SUB * 10 / 100)
TOTAL = SUB + 6_000                                     # Kの指示：諸経費 6,000
rows.append({"name": "諸経費", "rate": 10.0, "adj": (TOTAL - SUB) - k_raw})

data = {"header": {"name": "新和自動車工業㈱新築工事　追加工事（その3）", "client": "株式会社廣瀬住建", "honorific": "御中",
                   "date": "2026-12-17", "staff": "河口", "no": ""},
        "place": "", "validity": "発行日より1ヶ月", "remarks": "", "notes": [],
        "taxMode": "ex", "taxRate": 10, "rows": rows}
root = "/home/user/kd-mitsumori"
fname = "廣瀬住建_新和自動車_追加工事その3"; qname = "shinwa-tsuika3"
json.dump(data, open(f"{root}/見積/見積_{fname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(data, open(f"{root}/q/{qname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
url = "https://kd-mitsumori.pages.dev/#import=" + base64.urlsafe_b64encode(payload.encode()).decode().rstrip("=")
open(f"{root}/見積/取込リンク_{fname}.txt", "w").write(url + f"\nhttps://kd-mitsumori.pages.dev/#q={qname}\n")
for r in rows:
    if "qty" in r: print(f"  {(r['name']+' '+r['spec'])[:34]:36}{r['qty']:>3}{r['unit']}{r['price']:>8,}{r['qty']*r['price']:>9,}  {r['note']}")
print(f"小計 {SUB:,}／諸経費 {TOTAL - SUB:,}（10%={k_raw:,}）／計（税抜）{TOTAL:,}")
