# -*- coding: utf-8 -*-
"""エアコン取付工事（株式会社廣瀬住建 御中）R8.12.18
   Kの指示：名古屋市西区でエアコンを取外し、一宮市に持って行って取付。
     冷媒配管・ドレン・連絡線は取替（4ｍ）。運搬費・雑材費もみる。
   機種・容量は不明 → ルームエアコン 壁掛け 4.0kW以下として計上（★要確認）。
   単価（★は概算・要確認）：
     ・取外し ★12,000：ポンプダウン・室内機/室外機の取外し・梱包、既設配管等の撤去処分共（DB 壁掛け4.0kW 撤去費 7,340 に手間を加算）
     ・運搬費 ★15,000：名古屋市西区→一宮市（約20km）軽トラック・2名
     ・取付 24,500：DB ルームエアコン セパレート形壁掛け 4.0kW以下 据付け費（真空引き・試運転共）
     ・冷媒配管 2分3分 3,500/ｍ・ドレン管 断熱共 1,500/ｍ・連絡線 VVF1.6-3C 900/ｍ：ハウジングエアコン取替（R8.12）と同じ単価
   経費：雑材消耗品（Kの標準：雑材以外×1.03 を1万円単位に切捨て、小計以下なら1,000円単位）、
     諸経費 10%（新和 追加工事と同じ）、計を1,000円単位に切捨て。法定福利費は入れない（小工事）。
"""
import json, base64, math

def jsround(x): return math.floor(x + 0.5)

rows = []
def it(name, spec, qty, unit, price, note=""):
    rows.append({"name": name, "spec": spec, "qty": qty, "unit": unit, "price": int(price), "note": note})
    return qty * int(price)

s = 0
s += it("エアコン取外し", "名古屋市西区　ポンプダウン・室内機・室外機", 1, "台", 12_000, "★DB 壁掛け4.0kW 撤去費 7,340＋ポンプダウン・梱包。既設配管等の撤去処分共")
s += it("運搬費", "名古屋市西区→一宮市", 1, "式", 15_000, "★約20km 軽トラック・2名")
s += it("エアコン取付", "一宮市　室内機・室外機　真空引き・試運転共", 1, "台", 24_500, "DB ルームエアコン 壁掛け 4.0kW以下 据付け費。容量は★要確認")
s += it("冷媒配管", "2分3分　被覆銅管", 4, "ｍ", 3_500, "Kの指示 4ｍ取替。ハウジングエアコン取替と同じ単価（★材工）")
s += it("ドレン管", "断熱共", 4, "ｍ", 1_500, "Kの指示 4ｍ取替。同上")
s += it("連絡線", "VVF 1.6-3C", 4, "ｍ", 900, "Kの指示 4ｍ取替。DB VVF1.6-3C 管内")
others = s
SUB = int(others * 1.03) // 10_000 * 10_000
if SUB <= others: SUB = int(others * 1.03) // 1_000 * 1_000
ZAI = SUB - others
rows.append({"name": "雑材費", "spec": "", "qty": 1, "unit": "式", "price": ZAI, "note": "Kの標準：雑材以外×1.03 を切捨て"})
RATE = 10.0
k_raw = jsround(SUB * RATE / 100)
TOTAL = (SUB + k_raw) // 1000 * 1000                   # 計（税抜）を1,000円単位に切り捨て
rows.append({"name": "諸経費", "rate": RATE, "adj": TOTAL - SUB - k_raw})

data = {"header": {"name": "エアコン取付工事", "client": "株式会社廣瀬住建", "honorific": "御中",
                   "date": "2026-12-18", "staff": "河口", "no": ""},
        "place": "名古屋市西区（取外し）・一宮市（取付）", "validity": "発行日より1ヶ月", "remarks": "", "notes": [],
        "taxMode": "ex", "taxRate": 10, "rows": rows}
root = "/home/user/kd-mitsumori"
fname = "廣瀬住建_エアコン移設_名古屋西区から一宮"; qname = "hirose-ac-isetsu"
json.dump(data, open(f"{root}/見積/見積_{fname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(data, open(f"{root}/q/{qname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
url = "https://kd-mitsumori.pages.dev/#import=" + base64.urlsafe_b64encode(payload.encode()).decode().rstrip("=")
open(f"{root}/見積/取込リンク_{fname}.txt", "w").write(url + f"\nhttps://kd-mitsumori.pages.dev/#q={qname}\n")
for r in rows:
    if "qty" in r: print(f"  {(r['name']+' '+r['spec'])[:34]:36}{r['qty']:>3}{r['unit']}{r['price']:>8,}{r['qty']*r['price']:>9,}  {r['note']}")
print(f"雑材以外 {others:,}／小計 {SUB:,}（雑材 {ZAI:,}）／諸経費 {TOTAL - SUB:,}（10%={k_raw:,}）／計（税抜）{TOTAL:,}")
