# -*- coding: utf-8 -*-
"""小川様邸浴室改装工事（株式会社廣瀬住建 御中）R8.12.12
   Kの指示：R8.1.16 の見積（No.260106、計 60,000・消費税 6,000・合計 66,000）に追加を含めた見積に修正する。
     追加：ワイパー電源配線 1式 6,300／既設配線器具取替 1式 8,000／2室換気ダクト配管、ガラリ取付 1式 10,000
   元の見積の明細はそのまま（単価も同じ）。追加3行は元の明細の後ろに入れる。
   雑費：Kの標準（雑費以外×1.03 を1万円単位に切捨て。小計以下になるときは1,000円単位）。
   諸経費：元の見積と同じ割合（5,000／55,000 ≒ 9.1%）で、計を1,000円単位に切捨て。法定福利費は元の見積どおり入れない。
   表示は元の見積と同じく 税抜金額＋消費税（taxMode out）。
"""
import json, base64, math

def jsround(x): return math.floor(x + 0.5)

rows = []
def it(name, spec, qty, unit, price, note=""):
    rows.append({"name": name, "spec": spec, "qty": qty, "unit": unit, "price": int(price), "note": note})
    return qty * int(price)

s = 0
# --- R8.1.16 の見積（No.260106）のとおり ---
s += it("UB電源撤去・再接続", "", 1, "ケ所", 6_000)
s += it("分電盤改修", "100V→200V　ブレーカー取替", 1, "式", 6_800)
s += it("UB換気ダクト撤去・再取付", "", 1, "ケ所", 5_000)
s += it("浴暖リモコン配線・取付", "", 1, "ケ所", 6_500)
s += it("照明器具撤去・再取付", "洗面", 1, "台", 6_000)
s += it("壁付ファンヒーター撤去・再取付", "", 1, "台", 8_000)
s += it("配線器具撤去・再取付", "", 1, "式", 6_000)
s += it("洗面換気ガラリ取付（支給品）", "天井開口含む", 1, "台", 3_500)
s += it("ダクト配管", "100φ　洗面", 1, "ケ所", 5_000)
# --- R8.12.12 追加（Kの指示）---
s += it("ワイパー電源配線", "", 1, "式", 6_300, "R8.12.12 追加（Kの指示）")
s += it("既設配線器具取替", "", 1, "式", 8_000, "R8.12.12 追加（Kの指示）")
s += it("2室換気ダクト配管、ガラリ取付", "", 1, "式", 10_000, "R8.12.12 追加（Kの指示）")
others = s

SUB = int(others * 1.03) // 10_000 * 10_000
if SUB <= others or SUB - others < others * 0.01:
    SUB = int(others * 1.03) // 1_000 * 1_000
ZAI = SUB - others
rows.append({"name": "雑費", "spec": "", "qty": 1, "unit": "式", "price": ZAI, "note": "Kの標準（元の見積は 2,200）"})
K_RATE = 9.0                                            # 元の見積 5,000／55,000 ≒ 9.1%
k_raw = jsround(SUB * K_RATE / 100)
TOTAL = (SUB + k_raw) // 1000 * 1000
rows.append({"name": "諸経費", "rate": K_RATE, "adj": TOTAL - SUB - k_raw})

data = {"header": {"name": "小川様邸浴室改装工事", "client": "株式会社廣瀬住建", "honorific": "御中",
                   "date": "2026-12-12", "staff": "河口", "no": "260106"},   # No は元の見積（R8.1.16）
        "place": "", "validity": "発行日より1ヶ月", "remarks": "", "notes": [],
        "taxMode": "out", "taxRate": 10, "rows": rows}
root = "/home/user/kd-mitsumori"
fname = "廣瀬住建_小川様邸浴室改装工事"; qname = "ogawa-yokushitsu"
json.dump(data, open(f"{root}/見積/見積_{fname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(data, open(f"{root}/q/{qname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
url = "https://kd-mitsumori.pages.dev/#import=" + base64.urlsafe_b64encode(payload.encode()).decode().rstrip("=")
open(f"{root}/見積/取込リンク_{fname}.txt", "w").write(url + f"\nhttps://kd-mitsumori.pages.dev/#q={qname}\n")
for r in rows:
    if "qty" in r: print(f"  {(r['name']+' '+r['spec'])[:30]:32}{r['qty']:>3}{r['unit']:<3}{r['price']:>8,}{r['qty']*r['price']:>9,}  {r['note']}")
tax = jsround(TOTAL * 0.1)
print(f"雑費以外 {others:,}／小計 {SUB:,}（雑費 {ZAI:,}）／諸経費 {TOTAL-SUB:,}／計（税抜）{TOTAL:,}／消費税 {tax:,}／合計 {TOTAL+tax:,}")
