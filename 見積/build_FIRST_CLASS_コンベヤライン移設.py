# -*- coding: utf-8 -*-
"""株式会社PSI（R8.12.10版は株式会社FIRST CLASS）　コンベヤライン移設工事　R8.12.11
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

# R8.12.11 Kの指示：宛名を株式会社PSIに。内訳の金額を朱書き（26.12.11_河口電機.pdf）のとおりに直し、最後に値引きを入れる。
#   朱書き：両面 360,000×2、片面 180,000、電気配線 250,000、エアー配管 90,000、運送作業費 380,000、運送車両費は金額なし（削除）、
#           小計 1,620,000、諸経費 165,000、値引き −85,000、合計 1,700,000
#   （その前 R8.12.10：R6.6.10 の単価×1.1〜1.12、計 1,600,000）
s = 0
s += it("解体・再組立　コンベヤライン　12m　両面", "", 2, "組", 360_000, "朱書き 360,000（その前 308,000）")
memo("　制御盤、インバータ×2　コンベヤ×2")
memo("　LED照明×12　中継ボックス×14")
memo("　コンセント×24　エアー配管×2")
s += it("解体・再組立　コンベヤライン　12m　片面", "", 1, "組", 180_000, "朱書き 180,000（その前 154,000）")
memo("　制御盤、インバータ×1　コンベヤ×1")
memo("　LED照明×6　中継ボックス×7")
memo("　コンセント×12　エアー配管×2")
s += it("電気配線工事", "", 1, "式", 250_000, "朱書き 250,000（その前 202,000）")
s += it("エアー配管工事", "", 1, "式", 90_000, "朱書き 90,000（その前 84,000）")
s += it("運送作業費", "", 1, "式", 380_000, "朱書き 380,000（その前 308,000）")
# 運送車両費（その前 88,000）は朱書きで金額なし → 削除
others = s
assert others == 1_620_000
K_RATE = 10.0
K_AMT = 165_000                                        # 朱書き
k_raw = jsround(others * K_RATE / 100)
rows.append({"name": "諸経費", "rate": K_RATE, "adj": K_AMT - k_raw})
NEBIKI = 85_000
# 値引きは明細行にすると小計の前に並び諸経費の基準も変わるため、アプリの「値引」欄（discount）で入れる（諸経費の後に出る）
TOTAL = others + K_AMT - NEBIKI
assert TOTAL == 1_700_000

data = {"header": {"name": "コンベヤライン移設工事", "client": "株式会社PSI", "honorific": "御中",
                   "date": "2026-12-11", "staff": "河口", "no": "240617"},   # No は元の見積（R6.6.10）
        "place": "", "validity": "発行日より1ヶ月", "remarks": "",
        "notes": ["ベルトコンベヤの最終調整は含みません", "トラック等の運搬に必要な車両は含みません。"],
        "taxMode": "ex", "taxRate": 10, "discount": NEBIKI, "discountLabel": "出精値引き", "rows": rows}
root = "/home/user/kd-mitsumori"
fname = "FIRST_CLASS_コンベヤライン移設"; qname = "firstclass-conveyor"
json.dump(data, open(f"{root}/見積/見積_{fname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(data, open(f"{root}/q/{qname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
url = "https://kd-mitsumori.pages.dev/#import=" + base64.urlsafe_b64encode(payload.encode()).decode().rstrip("=")
open(f"{root}/見積/取込リンク_{fname}.txt", "w").write(url + f"\nhttps://kd-mitsumori.pages.dev/#q={qname}\n")
for r in rows:
    if r.get("qty"): print(f"  {r['name'][:30]:32}{r['qty']:>3}{r['unit']}{r['price']:>9,}{r['qty']*r['price']:>10,}  {r['note']}")
print(f"小計 {others:,}／諸経費 {K_AMT:,}／出精値引き -{NEBIKI:,}／計（税抜）{TOTAL:,}")
