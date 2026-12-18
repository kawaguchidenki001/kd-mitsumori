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
   R8.12.18 Kの指示：運搬費は「運搬費」だけ書いて諸経費の上（明細の最後）に。全体を安くして計 48,000 に
     （当初 84,000。各単価を約0.57倍：取外し 12,000→7,000／取付 24,500→14,000／冷媒配管 3,500→2,000／
      ドレン管 1,500→850／連絡線 900→500／運搬費 15,000→8,500。諸経費で 48,000 に合わせる）。
   続けて Kの指示：取外し 8,000、取付 20,000 に変更（他の行・諸経費 4,000 はそのまま）。
     雑材は Kの標準だと 1万円切捨てで 100円になるため、1,000円切捨て（1,100）にした。
   続けて Kの指示：諸経費 5,000、運搬費を 1,000円下げる（8,500→7,500）。
   R8.12.18 Kの指示：値引きを入れて 50,000円に、税込表示（No.261224＝Kのアプリの採番）。
     → 税込 50,000 ちょうどにする：計（税抜）45,455＋消費税 4,545（1円未満切り捨て）＝50,000。値引き＝55,000－45,455＝9,545。
       消費税は四捨五入だと 45,455→4,546（50,001）、45,454→4,545（49,999）で 50,000 ちょうどにならないため、この見積だけ切り捨て。
   続けて Kの指示：「税抜 50,000円に」→ 値引き 5,000、計（税抜）50,000＋消費税 5,000＝税込 55,000（税込表示のまま、消費税は通常の四捨五入に戻す）。
"""
import json, base64, math

def jsround(x): return math.floor(x + 0.5)

rows = []
def it(name, spec, qty, unit, price, note=""):
    rows.append({"name": name, "spec": spec, "qty": qty, "unit": unit, "price": int(price), "note": note})
    return qty * int(price)

s = 0
s += it("エアコン取外し", "名古屋市西区　ポンプダウン・室内機・室外機", 1, "台", 8_000, "R8.12.18 Kの指示 8,000（その前 7,000、当初 12,000）")
s += it("エアコン取付", "一宮市　室内機・室外機　真空引き・試運転共", 1, "台", 20_000, "R8.12.18 Kの指示 20,000（その前 14,000、当初 24,500＝DB 壁掛け4.0kW以下 据付け費）")
s += it("冷媒配管", "2分3分　被覆銅管", 4, "ｍ", 2_000, "Kの指示 4ｍ取替。同上（当初 3,500）")
s += it("ドレン管", "断熱共", 4, "ｍ", 850, "Kの指示 4ｍ取替。同上（当初 1,500）")
s += it("連絡線", "VVF 1.6-3C", 4, "ｍ", 500, "Kの指示 4ｍ取替。同上（当初 900）")
UNPAN = 7_500                                          # 運搬費（明細の最後に置く。雑材の計算には入れる）
others = s + UNPAN
SUB = int(others * 1.03) // 10_000 * 10_000
if SUB - others < others * 0.01: SUB = int(others * 1.03) // 1_000 * 1_000   # 雑材が1%未満（小計以下を含む）なら1,000円切捨て
ZAI = SUB - others
rows.append({"name": "雑材費", "spec": "", "qty": 1, "unit": "式", "price": ZAI, "note": "Kの標準：雑材以外×1.03 を切捨て"})
rows.append({"name": "運搬費", "spec": "", "qty": 1, "unit": "式", "price": UNPAN, "note": "Kの指示：運搬費のみ書いて諸経費の上に。当初 15,000（約20km 軽トラック・2名）"})
RATE = 10.0
k_raw = jsround(SUB * RATE / 100)
TOTAL = SUB + 5_000                                    # Kの指示：諸経費 5,000
rows.append({"name": "諸経費", "rate": RATE, "adj": TOTAL - SUB - k_raw})

PRE = 50_000                                           # Kの指示：計（税抜）50,000
DISC = TOTAL - PRE                                     # 値引き 5,000
data = {"header": {"name": "エアコン取付工事", "client": "株式会社廣瀬住建", "honorific": "御中",
                   "date": "2026-12-19", "staff": "河口", "no": "261224"},   # No は Kのアプリの採番
        "place": "名古屋市西区（取外し）・一宮市（取付）", "validity": "発行日より1ヶ月", "remarks": "", "notes": [],
        "discount": DISC, "discountLabel": "値引き", "taxRound": "",
        "taxMode": "in", "taxRate": 10, "rows": rows}
root = "/home/user/kd-mitsumori"
fname = "廣瀬住建_エアコン移設_名古屋西区から一宮"; qname = "hirose-ac-isetsu"
json.dump(data, open(f"{root}/見積/見積_{fname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(data, open(f"{root}/q/{qname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
url = "https://kd-mitsumori.pages.dev/#import=" + base64.urlsafe_b64encode(payload.encode()).decode().rstrip("=")
open(f"{root}/見積/取込リンク_{fname}.txt", "w").write(url + f"\nhttps://kd-mitsumori.pages.dev/#q={qname}\n")
for r in rows:
    if "qty" in r: print(f"  {(r['name']+' '+r['spec'])[:34]:36}{r['qty']:>3}{r['unit']}{r['price']:>8,}{r['qty']*r['price']:>9,}  {r['note']}")
print(f"雑材以外 {others:,}／小計 {SUB:,}（雑材 {ZAI:,}）／諸経費 {TOTAL - SUB:,}（10%={k_raw:,}）／値引き前 {TOTAL:,}／値引き {DISC:,}／計（税抜）{PRE:,}／消費税 {PRE*10//100:,}／税込 {PRE + PRE*10//100:,}")
