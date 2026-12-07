# -*- coding: utf-8 -*-
"""時計修繕（菖蒲池公園）蛍光ランプ・グローランプ取替（岐阜市長 柴橋正直 様）R8.12.7
   Kの指示：宛名 岐阜市長 柴橋正直 様（今後は「岐阜市」とだけ書いてあってもこの宛名にする）、修繕名 時計修繕、場所 菖蒲池公園。
     内訳は過去の見積（No.260510 R8.7.1 時計修繕 菖蒲池公園：アクリルパネル 21,000／高所作業車 1回 22,000／
     普通作業員 1.3人×25,400／諸経費 9,980、計 86,000、税込 94,600）の項目を参考に。
     内容：蛍光ランプ FCL40W 1個、グローランプ FG-4P 1個、高所作業車は要る。
   書き方：No.260510 と同じく 修繕名・修繕場所、税込表示（小計→諸経費→計→消費税）。自社住所は公共用。
     No.260510 の備考（検査時期・支払時期）は付記に書く。
   単価：高所作業車 1回 22,000・普通作業員 25,400（No.260510 と同じ）。普通作業員は ★1.0人（ランプ取替のみ）。
     蛍光ランプ ★2,500・グローランプ ★400（概算）。
   諸経費：No.260510 と同じく 約13%（9,980／76,020）、計を 1,000円単位に切り捨て。
"""
import json, base64, math

def jsround(x): return math.floor(x + 0.5)

rows = []
def it(name, spec, qty, unit, price, note=""):
    rows.append({"name": name, "spec": spec, "qty": qty, "unit": unit, "price": int(price), "note": note})
    return qty * int(price)

s = 0
s += it("蛍光ランプ", "FCL40W", 1, "個", 2_500, "★概算")
s += it("グローランプ", "FG-4P", 1, "個", 400, "★概算")
s += it("高所作業車", "", 1, "回", 15_000, "R8.12.7 Kの指示 15,000（No.260510 は 22,000）")
s += it("普通作業員", "", 1.0, "人", 25_400, "No.260510 と同じ単価。★1.0人（ランプ取替のみ。No.260510 は 1.3人）")
SUB = s
RATE = 13.0
k_raw = jsround(SUB * RATE / 100)
TOTAL = int(SUB + k_raw) // 1000 * 1000                # 計（税抜）を1,000円単位に切り捨て
rows.append({"name": "諸経費", "rate": RATE, "adj": int(TOTAL - SUB - k_raw)})

data = {"header": {"name": "時計修繕", "client": "岐阜市長　柴橋正直", "honorific": "様",
                   "date": "2026-12-07", "staff": "河口", "no": ""},
        "place": "菖蒲池公園", "validity": "発行日より1ヶ月", "remarks": "",
        "notes": ["検査時期：発注者が給付を終了した旨の通知を受けた日から10日以内",
                  "支払時期：発注者が適法な支払請求を受けた日から30日以内"],
        "addrKind": "public", "labelKind": "repair", "taxMode": "in", "taxRate": 10, "rows": rows}
root = "/home/user/kd-mitsumori"
fname = "菖蒲池公園_時計修繕_ランプ"; qname = "shoubuike-tokei-lamp"
json.dump(data, open(f"{root}/見積/見積_{fname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(data, open(f"{root}/q/{qname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
url = "https://kd-mitsumori.pages.dev/#import=" + base64.urlsafe_b64encode(payload.encode()).decode().rstrip("=")
open(f"{root}/見積/取込リンク_{fname}.txt", "w").write(url + f"\nhttps://kd-mitsumori.pages.dev/#q={qname}\n")
for r in rows:
    if "qty" in r: print(f"  {(r['name']+' '+r['spec'])[:24]:26}{r['qty']:>4}{r['unit']}{r['price']:>8,}{r['qty']*r['price']:>9,.0f}  {r['note']}")
tax = jsround(TOTAL * 0.1)
print(f"小計 {SUB:,.0f}／諸経費 {TOTAL - SUB:,.0f}（13%={k_raw:,}）／計（税抜）{TOTAL:,}／消費税 {tax:,}／合計（税込）{TOTAL + tax:,}")
