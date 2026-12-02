# -*- coding: utf-8 -*-
"""野倉様邸防犯カメラ取付工事（TP-Link Tapo C710）野倉様　R8.12.2
   Kの指示：TP-Link Tapo C710（設定含む）1台／電源配線 1カ所／SDカード 64GB 1枚／法定福利費なし。
   Tapo C710：センサーライト付き屋外パンチルトセキュリティカメラ（2K 300万画素・IP65）。
   単価（★は概算）：
     ・カメラ ★34,900＝本体 15,200（ジョーシン・ケーズデンキの Web 価格 税込13,400＝税抜12,182 を NET とし ÷0.8）
                       ＋取付・設定（アプリ・Wi-Fi 設定）19,700（0.5人工、39,480/人工）
     ・電源配線 ★14,500：Kの実績単価（見積No.260114）コンセント配線 専用・防水 14,500／ケ所
     ・SDカード 64GB ★2,000（microSDXC 64GB の相場）
   雑材消耗品：雑材以外×1.03 を切り捨て（Kの標準。1万円単位だとマイナスになるので1,000円単位）。
   法定福利費なし（Kの指示）。諸経費 12%、計は 1,000円単位に切り捨て（諸経費の adj）。
"""
import json, base64, math

def jsround(x): return math.floor(x + 0.5)
def sig(v):
    v = float(v); step = max(10, 10 ** (int(math.floor(math.log10(v))) + 1 - 3))
    return int(math.floor(v / step + 0.5)) * step

NIN = 28_200 * 1.4                                     # 39,480
rows = []
def it(name, spec, qty, unit, price, note=""):
    rows.append({"name": name, "spec": spec, "qty": qty, "unit": unit, "price": int(price), "note": note})
    return qty * int(price)

CAM = sig(13_400 / 1.1 / 0.8)                          # 15,200
SET = sig(NIN * 0.5)                                   # 19,700
s = 0
s += it("防犯カメラ取付", "TP-Link Tapo C710（設定含む）", 1, "台",   # 品名 R8.12.2 Kの指示（当初「防犯カメラ」）
         sig(CAM + SET), f"★本体 {CAM:,}（Web価格 税込13,400÷1.1÷0.8）＋取付・設定 {SET:,}（0.5人工）")
s += it("電源配線", "", 1, "ケ所", 14_500, "★Kの実績単価 コンセント配線 専用・防水 14,500／ケ所")
# R8.12.2 Kの指示：microSD 128GB に（当初は SDカード 64GB 2,000）
s += it("microSDカード", "128GB", 1, "枚", 3_000, "★microSDXC 128GB の相場")
others = s
SUB = int(others * 1.03) // 10_000 * 10_000            # Kの標準：雑材以外×1.03 を1万円単位に切り捨て
if SUB - others < others * 0.01:                       # 雑材がマイナスか1%未満になるときは 1,000円単位に
    SUB = int(others * 1.03) // 1_000 * 1_000
ZAI = SUB - others
s += it("雑材消耗品", "", 1, "式", ZAI, "小計の端数調整（Kの標準：雑材以外×1.03 を切り捨て）")
assert s == SUB
# 法定福利費なし（Kの指示）。R8.12.2 Kの指示：諸経費も無し（当初は 12%）
k_raw = 0
TOTAL = SUB
# R8.12.2 Kの指示：税込 50,000 になるように → 税抜 45,455＋消費税 4,545（1円未満切り捨て）。差額は出精値引きで
TARGET_IN = 50_000
PRE = -(-TARGET_IN * 100 // 110)                       # 税抜 45,455（切り上げ）。45,455×10%＝4,545.5 → 切り捨て 4,545
assert PRE + (PRE * 10 // 100) == TARGET_IN
NEBIKI = TOTAL - PRE
rows.append({"name": "出精値引き", "spec": "", "qty": 1, "unit": "式", "price": -NEBIKI, "note": f"税込{TARGET_IN:,}にする値引き（Kの指示）"})
TOTAL = PRE

data = {"header": {"name": "野倉様邸防犯カメラ取付工事", "client": "野倉", "honorific": "様",   # R8.12.2 Kの指示
                   "date": "2026-12-02", "staff": "河口", "no": ""},
        "place": "", "validity": "発行日より1ヶ月", "remarks": "", "notes": [],
        "taxMode": "in", "taxRound": "floor", "taxRate": 10, "rows": rows}   # 税込表示・消費税は1円未満切り捨て（R8.12.2）
root = "/home/user/kd-mitsumori"
fname = "防犯カメラ設置_TapoC710"; qname = "tapo-c710"
json.dump(data, open(f"{root}/見積/見積_{fname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(data, open(f"{root}/q/{qname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
url = "https://kd-mitsumori.pages.dev/#import=" + base64.urlsafe_b64encode(payload.encode()).decode().rstrip("=")
open(f"{root}/見積/取込リンク_{fname}.txt", "w").write(url + f"\nhttps://kd-mitsumori.pages.dev/#q={qname}\n")
for r in rows:
    if "qty" in r: print(f"  {(r['name']+' '+r['spec'])[:34]:36}{r['qty']:>2}{r['unit']}{r['price']:>8,}{r['qty']*r['price']:>8,}  {r['note']}")
print(f"小計 {SUB:,}／出精値引き -{NEBIKI:,}／計（税抜）{TOTAL:,}／消費税 {TOTAL*10//100:,}／税込 {TOTAL + TOTAL*10//100:,}")
