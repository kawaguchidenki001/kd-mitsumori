# -*- coding: utf-8 -*-
"""新和自動車工業㈱新築工事　追加工事（その2）（株式会社廣瀬住建 御中）R8.12.4
   Kの指示：この現場の追加の見積。宛名・現場名は添付の見積（No.261030 R8.10.30「新和自動車工業㈱新築工事 追加工事」
     株式会社廣瀬住建 御中、計 3,373,000）を参考に。
     照明器具取付 D1 増設 3台／電灯配線 D1 増設分 3台／アンテナ取付 UHF 壁掛 1式／アンテナ移設 1式／
     看板照明（内容は図面：看板照明 ご提案書 L-01〜05 v3 R8.11.11 の A案「庇の上から狭角投光器」）／
     看板照明電源配線 1カ所／自動点滅器取付（EE4518）看板用 1台
   書き方：No.261030 と同じく分類ごと（鑑は分類の計）、諸経費 約10%（No.261030 は 306,600／3,066,400＝10%）、法定福利費・雑材は無し。
   単価（★は概算・要確認）：
     ・照明器具取付 D1 90,000・電灯配線 5,600：No.261030 と同じ単価
     ・アンテナ取付 ★45,000（UHFアンテナ・壁面取付金具・同軸接続共）、アンテナ移設 ★25,000
     ・看板照明（図面 L-05 の主要材料 A案）：
         LED投光器 ECF3050N/NSAN8/DG ★42,400（定価70,600×0.6。富永に見積）／投光器取付 ★12,000（照射角度の調整共）
         器具架台 ★15,000／組、ハゼ金具 ★1,500／個、防水ジョイントボックス ★6,000／個、
         配線・配管 ★95,000（CV2sq-2C 30ｍ×740＋HIVE22 露出 25ｍ×2,910：DB 複合単価）、壁貫通・防水処理 ★15,000
     ・看板照明電源配線 ★35,000／ケ所、自動点滅器 EE4518 13,000（DB 電子式 100V 3A L形金具取付式）
   図面の「点灯制御：自動点滅器＋タイムスイッチ」のうち、タイムスイッチは Kの指示に無いので入れていない。
"""
import json, base64, math

def jsround(x): return math.floor(x + 0.5)
def sig(v):
    v = float(v); step = max(10, 10 ** (int(math.floor(math.log10(v))) + 1 - 3))
    return int(math.floor(v / step + 0.5)) * step

rows = []
def cat(n): rows.append({"type": "cat", "name": n})
def it(name, spec, qty, unit, price, note=""):
    rows.append({"name": name, "spec": spec, "qty": qty, "unit": unit, "price": int(price), "note": note})
    return qty * int(price)

s = 0
cat("電灯コンセント設備")
s += it("照明器具取付", "D1　増設", 3, "台", 90_000, "No.261030 と同じ単価")
s += it("電灯配線", "D1 増設分", 3, "ケ所", 5_600, "No.261030 と同じ単価")
cat("テレビ共聴設備")
s += it("アンテナ取付", "UHF　壁掛", 1, "式", 45_000, "★UHFアンテナ・壁面取付金具・同軸接続共")
s += it("アンテナ移設", "", 1, "式", 25_000, "★取外し・再取付・同軸延長")
cat("看板照明設備")
# R8.12.4 Kの指示：投光器 32,000、器具架台 1式 83,000、ハゼ金具・ジョイントボックスなし、配管配線 6,500、
#   看板照明電源 1式 16,000、自動点滅器 16,500（その前は 42,400・15,000×8組・1,500×16・6,000×8・95,000・35,000・13,000）
s += it("LED投光器", "ECF3050N/NSAN8/DG　狭角", 8, "台", 32_000, "Kの指示 32,000（岩崎電気 定価70,600）。図面 L-05 A案")
s += it("投光器取付", "照射角度調整共", 8, "台", 12_000, "★概算（庇上 約6.6m、夜間に照射角度を調整）")
s += it("器具架台", "溶融亜鉛めっき鋼製", 1, "式", 83_000, "Kの指示 1式 83,000（現場製作 8組）")
s += it("配管配線", "屋外用ケーブル・耐候性配管", 8, "ケ所", 6_500, "Kの指示 6,500（器具ごとの1カ所いくら）")
s += it("壁貫通", "防水処理共", 1, "式", 15_000, "★概算（庇上の外壁）")
s += it("看板照明電源配線", "", 1, "式", 16_000, "Kの指示 1式 16,000")
# R8.12.7 Kの指示：自動点滅器取付 EE4518 → タイマー取付 WTC5332W（パナソニック あけたらタイマ 親器、希望小売価格 12,500）。単価は 16,500 のまま
s += it("タイマー取付", "WTC5332W　看板用", 1, "台", 16_500, "Kの指示（自動点滅器 EE4518 から変更）。単価は前と同じ 16,500")
SUB = s
k_raw = jsround(SUB * 10 / 100)
TOTAL = (SUB + k_raw) // 1000 * 1000                   # 諸経費 約10%、計は1,000円単位に切り捨て（No.261030 と同じ形）
rows.append({"type": "cat", "name": "　"})                   # R8.12.7 1枚に：名前が全角空白の分類（見出し・計を出さない）の下に諸経費
rows.append({"name": "諸経費", "rate": 10.0, "adj": (TOTAL - SUB) - k_raw})

data = {"header": {"name": "新和自動車工業㈱新築工事　追加工事（その2）", "client": "株式会社廣瀬住建", "honorific": "御中",
                   "date": "2026-12-07", "staff": "河口", "no": "261206"},   # No は Kのアプリの採番（R8.12.4 の見積）
        "place": "", "validity": "発行日より1ヶ月", "remarks": "", "notes": [],
        "onePage": True,                                # R8.12.7 Kの指示：1枚の用紙に収める（分類の見出し・計も1枚に出す）
        "taxMode": "ex", "taxRate": 10, "rows": rows}
root = "/home/user/kd-mitsumori"
fname = "廣瀬住建_新和自動車_追加工事その2"; qname = "shinwa-tsuika2"
json.dump(data, open(f"{root}/見積/見積_{fname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(data, open(f"{root}/q/{qname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
url = "https://kd-mitsumori.pages.dev/#import=" + base64.urlsafe_b64encode(payload.encode()).decode().rstrip("=")
open(f"{root}/見積/取込リンク_{fname}.txt", "w").write(url + f"\nhttps://kd-mitsumori.pages.dev/#q={qname}\n")
for r in rows:
    if r.get("type") == "cat": print("【" + r["name"] + "】"); continue
    if "qty" in r: print(f"  {(r['name']+' '+r['spec'])[:34]:36}{r['qty']:>3}{r['unit']}{r['price']:>8,}{r['qty']*r['price']:>9,}  {r['note']}")
print(f"小計 {SUB:,}／諸経費 {TOTAL - SUB:,}（10%={k_raw:,}）／計（税抜）{TOTAL:,}")
