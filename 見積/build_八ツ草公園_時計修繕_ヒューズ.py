# -*- coding: utf-8 -*-
"""時計修繕（八ツ草公園）ヒューズ取替（岐阜市長 柴橋正直 様）R8.12.15
   Kの指示：「時計修繕（バッテリー・調査）見積書・請求書（八ツ草公園）.xls」を参考に見積を作る。ヒューズを取り替えた。
     参考（No.260424 R8.5.11）：蓄電池 1個 16,000／普通作業員 0.5人×25,400＝12,700／小計 28,700／雑費 12,000／
     諸経費 5,300（(小計＋雑費)×約13%）／計 46,000／消費税 4,600／合計（税込）50,600。
   今回：蓄電池をヒューズ（★1,000 概算）に替える。普通作業員 0.5人・雑費 12,000 は参考のまま。
   R8.12.15 Kの指示：雑費 500円、普通作業員 0.7人、諸経費 18%。続けて「千円単位に切り捨て」→ 計を1,000円単位に切り捨て（諸経費 adj で調整）。書き方は参考と同じ（修繕名・修繕場所、税込表示、検査時期・支払時期）。
"""
import json, base64, math

def jsround(x): return math.floor(x + 0.5)

rows = []
def it(name, spec, qty, unit, price, note=""):
    rows.append({"name": name, "spec": spec, "qty": qty, "unit": unit, "price": int(price), "note": note})
    return qty * int(price)

s = 0
s += it("ヒューズ", "", 1, "個", 1_000, "★概算（参考 No.260424 は 蓄電池 16,000）")
s += it("普通作業員", "", 0.7, "人", 25_400, "Kの指示 0.7人（単価は参考 No.260424 と同じ 25,400）")
s += it("雑費", "", 1, "式", 500, "Kの指示 500（参考 No.260424 は 12,000）")
SUB = s
RATE = 18.0                                            # Kの指示
k_raw = jsround(SUB * RATE / 100)
TOTAL = int(SUB + k_raw) // 1000 * 1000                # 計（税抜）を1,000円単位に切り捨て（Kの指示）
rows.append({"name": "諸経費", "rate": RATE, "adj": int(TOTAL - SUB - k_raw)})

data = {"header": {"name": "時計修繕", "client": "岐阜市長　柴橋正直", "honorific": "様",
                   "date": "2026-12-15", "staff": "河口", "no": ""},
        "place": "八ツ草公園", "validity": "発行日より1ヶ月", "remarks": "",
        "notes": ["検査時期：発注者が給付を終了した旨の通知を受けた日から10日以内",
                  "支払時期：発注者が適法な支払請求を受けた日から30日以内"],
        "addrKind": "public", "labelKind": "repair", "taxMode": "in", "taxRate": 10, "rows": rows}
root = "/home/user/kd-mitsumori"
fname = "八ツ草公園_時計修繕_ヒューズ"; qname = "yatsukusa-tokei-fuse"
json.dump(data, open(f"{root}/見積/見積_{fname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(data, open(f"{root}/q/{qname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
url = "https://kd-mitsumori.pages.dev/#import=" + base64.urlsafe_b64encode(payload.encode()).decode().rstrip("=")
open(f"{root}/見積/取込リンク_{fname}.txt", "w").write(url + f"\nhttps://kd-mitsumori.pages.dev/#q={qname}\n")
for r in rows:
    if "qty" in r: print(f"  {(r['name']+' '+r['spec'])[:24]:26}{r['qty']:>4}{r['unit']}{r['price']:>8,}{r['qty']*r['price']:>9,.0f}  {r['note']}")
tax = jsround(TOTAL * 0.1)
print(f"小計 {SUB:,.0f}／諸経費 {TOTAL - SUB:,.0f}（18%={k_raw:,}）／計（税抜）{TOTAL:,}／消費税 {tax:,}／合計（税込）{TOTAL + tax:,}")
