# -*- coding: utf-8 -*-
"""株式会社FIRST CLASS　コンベヤライン移設工事　R8.12.10
   Kの指示：R6.6.10 の見積（No.240617、1,450,000円）と内容は全く同じで、今の金額に単価を直す。
            ※で「トラック等の運搬に必要な車両は含みません。」を追記。
   単価の直し方（R6.6 → R8.12）：
     ・公共工事設計労務単価の全国平均は R7.3 +6.0%、R8.3 +4.5% で、R6 比 約1.108倍。
     ・労務が主の項目（解体・再組立、運送作業費、運送車両費）は ×1.1。
     ・材料を含む項目（電気配線工事・エアー配管工事）は銅・樹脂の値上がりも見て ×1.12。
     ・諸経費は元の見積と同じ割合（約10%）で、計を1万円単位に合わせる。
   元の見積と同じく法定福利費は入れない（内容は全く同じ、の指示）。
"""
import json, base64, math

def jsround(x): return math.floor(x + 0.5)
def sig(v):
    v = float(v); step = max(10, 10 ** (int(math.floor(math.log10(v))) + 1 - 3))
    return int(math.floor(v / step + 0.5)) * step

rows = []
def it(name, spec, qty, unit, price, note=""):
    rows.append({"name": name, "spec": spec, "qty": qty, "unit": unit, "price": int(price), "note": note})
    return qty * int(price)
def memo(text):
    """内容の説明行（数量・単位・単価・金額は空欄）"""
    rows.append({"name": text, "spec": "", "qty": 0, "unit": "　", "price": 0})

L, M = 1.10, 1.12
s = 0
s += it("解体・再組立　コンベヤライン　12m　両面", "", 2, "組", sig(280_000 * L), "R6 280,000×1.1")
memo("　制御盤、インバータ×2　コンベヤ×2")
memo("　LED照明×12　中継ボックス×14")
memo("　コンセント×24　エアー配管×2")
s += it("解体・再組立　コンベヤライン　12m　片面", "", 1, "組", sig(140_000 * L), "R6 140,000×1.1")
memo("　制御盤、インバータ×1　コンベヤ×1")
memo("　LED照明×6　中継ボックス×7")
memo("　コンセント×12　エアー配管×2")
s += it("電気配線工事", "", 1, "式", sig(180_000 * M), "R6 180,000×1.12")
s += it("エアー配管工事", "", 1, "式", sig(75_000 * M), "R6 75,000×1.12")
s += it("運送作業費", "", 1, "式", sig(280_000 * L), "R6 280,000×1.1")
s += it("運送車両費", "", 1, "式", sig(80_000 * L), "R6 80,000×1.1")
others = s

K_RATE = 10.0                                          # 元の見積の諸経費 135,000／1,315,000 ≒ 10.3%
k_raw = jsround(others * K_RATE / 100)
TOTAL = (others + jsround(others * 0.103)) // 10_000 * 10_000
K_AMT = TOTAL - others
rows.append({"name": "諸経費", "rate": K_RATE, "adj": K_AMT - k_raw})

data = {"header": {"name": "コンベヤライン移設工事", "client": "株式会社FIRST CLASS", "honorific": "御中",
                   "date": "2026-12-10", "staff": "河口", "no": "240617"},   # No は元の見積（R6.6.10）
        "place": "", "validity": "発行日より1ヶ月", "remarks": "",
        "notes": ["ベルトコンベヤの最終調整は含みません", "トラック等の運搬に必要な車両は含みません。"],
        "taxMode": "ex", "taxRate": 10, "rows": rows}
root = "/home/user/kd-mitsumori"
fname = "FIRST_CLASS_コンベヤライン移設"; qname = "firstclass-conveyor"
json.dump(data, open(f"{root}/見積/見積_{fname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(data, open(f"{root}/q/{qname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
url = "https://kd-mitsumori.pages.dev/#import=" + base64.urlsafe_b64encode(payload.encode()).decode().rstrip("=")
open(f"{root}/見積/取込リンク_{fname}.txt", "w").write(url + f"\nhttps://kd-mitsumori.pages.dev/#q={qname}\n")
for r in rows:
    if r.get("qty"): print(f"  {r['name'][:30]:32}{r['qty']:>3}{r['unit']}{r['price']:>9,}{r['qty']*r['price']:>10,}  {r['note']}")
print(f"小計 {others:,}／諸経費 {K_AMT:,}（{K_AMT/others*100:.1f}%）／計（税抜）{TOTAL:,}（R6 1,450,000 の {TOTAL/1_450_000:.3f}倍）")
