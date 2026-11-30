# -*- coding: utf-8 -*-
"""輪之内給食センター 空調機更新に伴う電気工事（概算）（戸島工業株式会社 御中）R8.11.30
   戸島工業さんのメール：エコアイス空調機（氷蓄熱）を空冷空調機に更新する見積と現調立ち会いの依頼。
     既設エコアイスの完成図面は無い。改修電気設計図（大建設計 E001〜E011、輪之内町学校給食センター施設改修工事）には
     エコアイスの動力が入っていない。仕様書：日立 RAS-P140TV1（室外機 3φ200V 運転電流10.4A）、
     RT-P95T1（蓄熱ユニット 1φ200V）、RPC-KP140K（室内機）。「外機はツイン用の280だと思う（仕様書は140）」。
   資料から読めたこと：既設 1階換気平面図（M013）に 氷蓄熱①〜⑥ の室内機が各2台（計12台）→ 6系統（ツイン）。
     写真：屋外のひさし下に 室外機（140形の2段積み）と 蓄熱ユニット（エコ・アイス mini）が並ぶ。台数は現調で確認。
   ★概算の前提（現調で確定）：
     ・新設は空冷パッケージ 室外機 280形（3φ200V）×6系統、室内機12台（機種は戸島工業さんの選定待ち）
     ・既設の動力配線（140形用）は容量不足として、室外機ごとに CVT14sq で引き直し（1ケ所 15ｍ＋屋外露出の配管 HIVE28 10ｍ）
     ・動力盤の分岐ブレーカーを ELCB 3P 50A に取替（盤に空きがある前提）、室外機の手元開閉器（屋外用）を新設
     ・室内外の伝送線（EM-CEE1.25-2C 30ｍ）とリモコン（1系統1台）は新設、室内機の電源は既設を接続替え
     ・機器の撤去・据付・冷媒配管・ドレンは機械工事
   単価：積算単価DB（tanka-search unit_prices.json）の複合単価。人工は 28,200×1.4＝39,480。
   雑材消耗品：雑材以外×1.03 を 1万円単位に切り捨てた額を小計に（Kの標準）。法定福利費 16.5%（100円単位切捨て）、
   諸経費 12%、計は 1,000円単位に切り捨て（諸経費の adj）。
"""
import json, base64, math

def jsround(x): return math.floor(x + 0.5)
def sig(v):
    v = float(v); step = max(10, 10 ** (int(math.floor(math.log10(v))) + 1 - 3))
    return int(math.floor(v / step + 0.5)) * step

NIN = 28_200 * 1.4                                     # 39,480
SYS = 6                                                # 系統数（氷蓄熱①〜⑥）
rows = []
def it(name, spec, qty, unit, price, lab_ratio, note=""):
    price = int(price)
    rows.append({"name": name, "spec": spec, "qty": qty, "unit": unit, "price": price, "note": note,
                 "pl": jsround(price * lab_ratio)})
    return qty * price

s = 0
s += it("既設エコアイス 電源・操作配線 切離し撤去", "室外機・蓄熱ユニット", SYS, "系統", sig(NIN * 0.5), 2/3,
        "★0.5人工/系統（機器の撤去は機械工事）")
PW = sig(15 * 2_930 + 10 * 3_610)                      # CVT14 管内 2,930×15ｍ＋HIVE28 露出 3,610×10ｍ
s += it("室外機電源配線", "CVT14sq　配管共", SYS, "ケ所", PW, (15 * 1_043 + 10 * 2_171) / (15 * 2_930 + 10 * 3_610),
        "★1ケ所 CVT14 15ｍ（DB 2,930）＋HIVE28 露出 10ｍ（DB 3,610）")
s += it("動力盤 分岐ブレーカー取替", "ELCB 3P 50A", SYS, "個", 38_900, 15_736 / 38_900, "DB 漏電遮断器 ELCB 3P 50A 30mA（盤に空きがある前提）")
s += it("手元開閉器", "漏電保護用　3P 50A　屋外用", SYS, "個", 34_800, 15_736 / 34_800, "★DB 手元開閉器（漏電保護用）3P 50AF 屋外用。要否は現調で確認")
DEN = sig(30 * 810 + 4_500)                            # EM-CEE1.25-2C 管内 810×30ｍ＋リモコン取付 4,500（No.260912）
s += it("室内外伝送線・リモコン配線", "EM-CEE 1.25sq-2C　リモコン取付共", SYS, "系統", DEN, (30 * 423 + 3_000) / (30 * 810 + 4_500),
        "★1系統 30ｍ（DB 810）＋リモコン取付 4,500（No.260912 と同じ）")
s += it("室内機電源 接続替え", "", 12, "台", sig(NIN * 0.125), 2/3, "★0.125人工/台")
s += it("試運転調整立会", "", 1, "式", sig(NIN), 2/3, "1人工")
others = s
SUB = int(others * 1.03) // 10_000 * 10_000            # Kの標準：雑材以外×1.03 を1万円単位に切り捨て
ZAI = SUB - others
rows.append({"name": "雑材消耗品", "spec": "", "qty": 1, "unit": "式", "price": ZAI, "note": "小計を1万円単位にする端数調整（Kの標準）", "pl": 0})
s += ZAI
assert s == SUB

labor = sum(r["qty"] * r["pl"] for r in rows)
w_raw = jsround(labor * 16.5 / 100); W_AMT = w_raw // 100 * 100
k_raw = jsround(SUB * 12 / 100)
TOTAL = (SUB + W_AMT + k_raw) // 1000 * 1000
K_AMT = TOTAL - SUB - W_AMT
rows.append({"name": "法定福利費", "welfare": 16.5, "adj": W_AMT - w_raw})
rows.append({"name": "諸経費", "rate": 12.0, "adj": K_AMT - k_raw})

data = {"header": {"name": "輪之内給食センター 空調機更新工事に伴う電気工事（概算）",
                   "client": "戸島工業株式会社", "honorific": "御中", "date": "2026-11-30", "staff": "河口", "no": ""},
        "place": "輪之内町学校給食センター", "validity": "発行日より1ヶ月", "remarks": "",
        "notes": ["概算です。現地調査（動力盤・既設配線の確認）のうえ確定します",
                  "新設空調機は空冷パッケージ 280形×6系統（室内機12台）として算出しています",
                  "空調機器の撤去・据付、冷媒配管・ドレン配管は機械工事です"],
        "taxMode": "ex", "taxRate": 10, "rows": rows}
root = "/home/user/kd-mitsumori"
fname = "戸島工業_輪之内給食センター_空調機更新電気_概算"; qname = "wanouchi-kyushoku-ac"
json.dump(data, open(f"{root}/見積/見積_{fname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(data, open(f"{root}/q/{qname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
url = "https://kd-mitsumori.pages.dev/#import=" + base64.urlsafe_b64encode(payload.encode()).decode().rstrip("=")
open(f"{root}/見積/取込リンク_{fname}.txt", "w").write(url + f"\nhttps://kd-mitsumori.pages.dev/#q={qname}\n")
for r in rows:
    if "qty" in r: print(f"  {(r['name']+' '+r['spec'])[:38]:40}{r['qty']:>3}{r['unit']}{r['price']:>8,}{r['qty']*r['price']:>10,}  pl{r['pl']:>6}  {r['note']}")
print(f"小計 {SUB:,}／法定福利費 {W_AMT:,}（労務費 {labor:,}×16.5%={w_raw:,}）／諸経費 {K_AMT:,}（12%={k_raw:,}）／計（税抜）{TOTAL:,}")
