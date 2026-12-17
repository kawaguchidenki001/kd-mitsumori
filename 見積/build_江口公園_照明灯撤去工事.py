# -*- coding: utf-8 -*-
"""照明灯撤去工事（江口公園）（岐阜市長 柴橋正直 様）R8.12.11
   Kの指示：参考見積（No.260930 R8.9.30 照明灯撤去工事 加納公園：処分費及び運搬費 5,200／埋戻し費 8,000／
     電工 1人 28,200／高所作業車 1日 15,000／諸経費 8,600、計 65,000、税込 71,500）を参考に作る。
     修繕名は同じ（照明灯撤去工事）、場所は江口公園。高所作業車はなし、電工は2人工、処分運搬 8,000、埋戻し 10,000。
   単価：電工 28,200（R8 公共工事設計労務単価、参考見積と同じ）。
   諸経費：参考見積と同じく 約15%（8,600／56,400）、計を 1,000円単位に切り捨て。税込表示。
   見出しは「修繕名・修繕場所」（labelKind repair）。
   R8.12.17 Kの指示（江口公園見積修正.docx の内訳案、総額 税込93,500 は変わらず）：
     処分費及び運搬費 8,000／撤去跡復旧費（電線保護管設置・コンクリート復旧）10,000（「埋戻し費」から名称変更）／
     高所作業車使用料 0.5日×20,000（電工から分けて新設）／電工（照明灯撤去・配線処理）1.6人×29,000＝46,400／諸経費 10,600。
   R8.12.17 岐阜市 公園整備課のメール（見積書について追加のお願い）：日付 R8.12.17、見出し「修繕名・修繕場所」→「工事名・工事場所」、
     内訳は上記どおり（税抜85,000・税込93,500 は変更なし）→ labelKind を ""（工事名・工事場所）に。
     続けて Kの指示：電工の摘要「照明灯撤去・配線処理」を外す。
"""
import json, base64, math

def jsround(x): return math.floor(x + 0.5)

rows = []
def it(name, spec, qty, unit, price, note=""):
    rows.append({"name": name, "spec": spec, "qty": qty, "unit": unit, "price": int(price), "note": note})
    return qty * int(price)

s = 0
s += it("処分費及び運搬費", "", 1, "式", 8_000, "R8.12.17 修正案どおり 8,000（R8.12.11 は 10,000）")
s += it("撤去跡復旧費", "電線保護管設置・コンクリート復旧", 1, "式", 10_000, "R8.12.17 修正案：「埋戻し費」から名称変更。10,000（R8.12.11 は 8,000）")
s += it("高所作業車使用料", "", 0.5, "日", 20_000, "R8.12.17 修正案：電工から分けて新設")
s += it("電工", "", 1.6, "人", 29_000, "R8.12.17 修正案：1.6人×29,000＝46,400（R8.12.11 は 2人×28,200）")
SUB = s
RATE = 15.0
k_raw = jsround(SUB * RATE / 100)
TOTAL = int(SUB + k_raw) // 1000 * 1000                   # 計（税抜）を1,000円単位に切り捨て
rows.append({"name": "諸経費", "rate": RATE, "adj": int(round(TOTAL - SUB - k_raw))})

data = {"header": {"name": "照明灯撤去工事", "client": "岐阜市長　柴橋正直", "honorific": "様",
                   "date": "2026-12-17", "staff": "河口", "no": ""},
        "place": "江口公園", "validity": "発行日より1ヶ月", "remarks": "",
        "notes": ["検査時期：発注者が給付を終了した旨の通知を受けた日から10日以内",
                  "支払時期：発注者が適法な支払請求を受けた日から30日以内"],
        "addrKind": "public", "labelKind": "", "taxMode": "in", "taxRate": 10, "rows": rows}
root = "/home/user/kd-mitsumori"
fname = "江口公園_照明灯撤去工事"; qname = "eguchi-shoumei-tekkyo"
json.dump(data, open(f"{root}/見積/見積_{fname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(data, open(f"{root}/q/{qname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
url = "https://kd-mitsumori.pages.dev/#import=" + base64.urlsafe_b64encode(payload.encode()).decode().rstrip("=")
open(f"{root}/見積/取込リンク_{fname}.txt", "w").write(url + f"\nhttps://kd-mitsumori.pages.dev/#q={qname}\n")
for r in rows:
    if "qty" in r: print(f"  {(r['name']+' '+r['spec'])[:30]:32}{r['qty']:>3}{r['unit']}{r['price']:>8,}{r['qty']*r['price']:>9,.0f}  {r['note']}")
tax = jsround(TOTAL * 0.1)
print(f"小計 {SUB:,.0f}／諸経費 {TOTAL - SUB:,.0f}（15%={k_raw:,}）／計（税抜）{TOTAL:,}／消費税 {tax:,}／合計（税込）{TOTAL + tax:,}")
