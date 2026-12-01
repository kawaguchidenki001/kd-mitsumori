# -*- coding: utf-8 -*-
"""ハウジングエアコン取替工事（三菱 壁埋込形 MTZ-4526AS）R8.11.30　株式会社廣瀬工務店 御中／岐阜市菅生
   Kの指示：MTZ-4526AS（仕様書 SY-MTZ4526AS）と同等品の旧型番から取替。
     既設の配管は隠蔽配管だが使用せず、新たに露出で配管（約4ｍ）。壁貫通 70φ と外部化粧ダクトも必要。
     連絡線・ドレン管も新しくする。撤去品処分費も必要。
   仕様書：MTZ-4526AS（室内 MTZ-4526AS-IN／室外 MUTZ-4526AS）冷房4.5kW 単相200V、液6.35／ガス9.52、
     前面グリル MAC-726/727/728TG・据付枠 MAC-603TW は別売。
   単価（★は概算・要確認）：
     ・本体：R8.11.30 Kの指示で支給品（金額0）。当初は ★223,000：販売店の掲載価格（Web検索の結果）税込196,350＝税抜178,500 を NET とし ÷0.8（定価は税込654,500）
     ・前面グリル ★47,800：販売店 税込42,075＝税抜38,250 ÷0.8。色（白木726／ホワイト727／素地728）は要確認
     ・据付枠 ★9,560：販売店 税込8,415＝税抜7,650 ÷0.8。既設の据付枠が使える場合は不要
     ・取付 37,700：DB ルームエアコン セパレート形床置き 4.5kW以下 据付け費（壁埋込形の項目が無いので代用）
     ・撤去 11,300：同 撤去費
     ・冷媒配管 ★3,500/ｍ・ドレン管 ★1,500/ｍ・外部化粧ダクト ★4,500/ｍ＋付属品 ★5,000：DB に無いので概算（材工）
     ・連絡線 900/ｍ：DB VVF1.6-3C 管内
     ・壁貫通 70φ 11,900：DB 機械はつり（ダイヤモンドカッター）口径75mm 厚さ120〜150mm（コンクリート壁の場合）
     ・撤去品処分費 ★6,000（家電リサイクル料金・運搬）
   雑材消耗品：雑材以外×1.03 を 1万円単位に切り捨てた額を小計に（Kの標準）。法定福利費 16.5%（100円単位切捨て）、
   諸経費 12%、計は 1,000円単位に切り捨て（諸経費の adj）。
"""
import json, base64, math

def jsround(x): return math.floor(x + 0.5)
def sig(v):
    v = float(v); step = max(10, 10 ** (int(math.floor(math.log10(v))) + 1 - 3))
    return int(math.floor(v / step + 0.5)) * step

rows = []
def it(name, spec, qty, unit, price, lab_ratio, note=""):
    price = int(price)
    rows.append({"name": name, "spec": spec, "qty": qty, "unit": unit, "price": price, "note": note,
                 "pl": jsround(price * lab_ratio)})
    return qty * price

s = 0
# R8.11.30 Kの指示：エアコン本体は支給（当初は 販売店 税込196,350÷1.1÷0.8＝223,000）
rows.append({"name": "ハウジングエアコン（壁埋込形）", "spec": "MTZ-4526AS　4.5kW（支給品）", "qty": 1, "unit": "台",
             "price": 0, "zero": True, "note": "Kの指示：本体は支給", "pl": 0})
# R8.11.30 Kの指示：前面グリル・据付枠も支給（当初は 47,800・9,560）
rows.append({"name": "前面グリル", "spec": "MAC-726/727/728TG（支給品）", "qty": 1, "unit": "台", "price": 0, "zero": True,
             "note": "Kの指示：支給", "pl": 0})
rows.append({"name": "据付枠", "spec": "MAC-603TW（支給品）", "qty": 1, "unit": "台", "price": 0, "zero": True,
             "note": "Kの指示：支給", "pl": 0})
s += it("既設エアコン撤去", "壁埋込形　室内機・室外機", 1, "台", 11_300, 2/3, "DB ルームエアコン 床置き4.5kW 撤去費で代用。既設隠蔽配管は端末処理")
s += it("エアコン取付工事", "室内機・室外機　試運転共", 1, "台", 37_700, 25_662 / 37_700, "DB ルームエアコン セパレート形床置き 4.5kW以下 据付け費で代用")
s += it("冷媒配管", "2分3分　被覆銅管　露出", 4, "ｍ", 3_500, 0.5, "★概算（材工）")
s += it("連絡線", "VVF 1.6-3C", 4, "ｍ", 900, 479 / 900, "DB VVF1.6-3C 管内")
s += it("ドレン管", "断熱共", 4, "ｍ", 1_500, 0.5, "★概算（材工）")
s += it("壁貫通", "70φ", 1, "ケ所", 11_900, 8_064 / 11_900, "DB 機械はつり 口径75mm 厚さ120〜150mm（コンクリート壁の場合）")
s += it("外部化粧ダクト", "", 2, "ｍ", 4_500, 0.5, "★概算（材工）。R8.12.1 Kの指示で 2ｍ（当初 4ｍ）")
s += it("同上付属品", "ウォールカバー・コーナー等", 1, "式", 5_000, 0.3, "★概算")
s += it("撤去品処分費", "", 1, "式", 6_000, 0, "★家電リサイクル料金・運搬")
others = s
SUB = int(others * 1.03) // 10_000 * 10_000            # Kの標準：雑材以外×1.03 を1万円単位に切り捨て
if SUB <= others:                                      # 1万円単位では雑材がマイナスになるときは 1,000円単位に
    SUB = int(others * 1.03) // 1_000 * 1_000
ZAI = SUB - others
rows.append({"name": "雑材消耗品", "spec": "", "qty": 1, "unit": "式", "price": ZAI, "note": "小計の端数調整（Kの標準：雑材以外×1.03 を切り捨て）", "pl": 0})
s += ZAI
assert s == SUB

labor = sum(r["qty"] * r["pl"] for r in rows)
w_raw = jsround(labor * 16.5 / 100)
W_AMT = 0                                              # R8.12.1 Kの指示：法定福利費なし（当初は 労務費×16.5%）
k_raw = jsround(SUB * 12 / 100)
TOTAL = (SUB + W_AMT + k_raw) // 1000 * 1000
K_AMT = TOTAL - SUB - W_AMT
rows.append({"name": "諸経費", "rate": 12.0, "adj": K_AMT - k_raw})

data = {"header": {"name": "ハウジングエアコン取替工事", "client": "株式会社廣瀬工務店", "honorific": "御中",   # R8.11.30 Kの指示
                   "date": "2026-12-01", "staff": "河口", "no": "261118"},   # No は Kのアプリの採番（R8.11.30 の見積）
        "place": "岐阜市菅生", "validity": "発行日より1ヶ月", "remarks": "",
        "notes": ["既設の隠蔽配管は使用せず、新たに露出配管（外部化粧ダクト）とします",
                  "電源は既設を利用します"],
        "taxMode": "ex", "taxRate": 10, "rows": rows}
root = "/home/user/kd-mitsumori"
fname = "ハウジングエアコン取替_MTZ4526AS"; qname = "housing-ac-mtz4526"
json.dump(data, open(f"{root}/見積/見積_{fname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(data, open(f"{root}/q/{qname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
url = "https://kd-mitsumori.pages.dev/#import=" + base64.urlsafe_b64encode(payload.encode()).decode().rstrip("=")
open(f"{root}/見積/取込リンク_{fname}.txt", "w").write(url + f"\nhttps://kd-mitsumori.pages.dev/#q={qname}\n")
for r in rows:
    if "qty" in r: print(f"  {(r['name']+' '+r['spec'])[:38]:40}{r['qty']:>3}{r['unit']}{r['price']:>9,}{r['qty']*r['price']:>9,}  pl{r['pl']:>6}  {r['note']}")
print(f"小計 {SUB:,}／法定福利費 {W_AMT:,}（労務費 {labor:,}×16.5%={w_raw:,}）／諸経費 {K_AMT:,}（12%={k_raw:,}）／計（税抜）{TOTAL:,}")
