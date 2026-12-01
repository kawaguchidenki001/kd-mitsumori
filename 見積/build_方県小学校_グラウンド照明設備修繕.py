# -*- coding: utf-8 -*-
"""方県小学校グラウンド照明設備修繕（岐阜市長 柴橋正直 御中）R8.11.30
   Kの指示：過去の見積を参考に。件名は方県小学校。内訳・数量は同じ、単価は且格小に合わせる。
     参考① 鏡島小学校グラウンド照明設備取替工事 No.250602（R7.6.4）：LED投光器 LD-240D 12台、計（税込）1,221,000
     参考② 且格小学校グラウンド照明設備修繕 No.260827（R8.8.28）：同じ品目で 2台、計（税込）260,700
   R8.11.30 Kの回答：数量は鏡島小と同じ12台。
   単価：器具・部材（単価のある行）は両方とも同じ。式の行は且格小の金額を1台あたりにして ×12台
     （電線管・雑材・撤去品処分費は鏡島小と同じ額になる。取替工料 85,000÷2×12＝510,000、
      高所作業車 20,000÷2×12＝120,000）→ R8.11.30 Kの指示で 取替工料・高所作業車は鏡島小の1.1倍程度に。
   諸経費：且格小と同じく約12%、小計を1万円単位に切り捨て（税込も1,000円単位になる）。税込表示（参考と同じく 小計＋消費税）。
"""
import json, base64, math

def jsround(x): return math.floor(x + 0.5)
def sig(v):
    v = float(v); step = max(10, 10 ** (int(math.floor(math.log10(v))) + 1 - 3))
    return int(math.floor(v / step + 0.5)) * step

N = 12                                   # 投光器の台数（鏡島小と同じ）
K = N / 2                                # 且格小（2台）からの倍率
rows = []
def it(name, spec, qty, unit, price, note=""):
    rows.append({"name": name, "spec": spec, "qty": qty, "unit": unit, "price": int(price), "note": note})
    return qty * int(price)

s = 0
s += it("LED投光器", "LD-240D", N, "台", 32_000)
s += it("落下防止ワイヤー", "JD-004K", N, "個", 900)
s += it("アイボルト", "SUS　M12", N, "個", 1_100)
s += it("リングキャッチ", "SUS　M6", N, "個", 550)
s += it("投光器取付架台", "PDP2221", N // 2, "組", 11_100)
s += it("取付台座", "TFB-13901N", N, "個", 7_200)
s += it("ケーブル", "CVV2sq-3c", 18, "ｍ", 250, "鏡島小と同じ 18ｍ")
s += it("電線管", "支持材含む", 1, "式", 2_500 * K, "且格小 2,500÷2×12")
s += it("雑材・消耗品", "", 1, "式", 2_800 * K, "且格小 2,800÷2×12")
# R8.11.30 Kの指示：取替工料・高所作業車は鏡島小の1.1倍程度（当初は且格小の1台あたり×12＝510,000・120,000）
s += it("取替工料", "", 1, "式", sig(314_000 * 1.1), "鏡島小 314,000×1.1")
s += it("高所作業車使用", "", 1, "式", 60_000, "R8.12.1 Kの指示 1式 60,000（その前は 鏡島小 1日 56,000×1.1＝61,600）")
s += it("撤去品処分費", "", 1, "式", 6_000 * K, "且格小 6,000÷2×12")
NET = s
SUB = jsround(NET * 1.12) // 10_000 * 10_000     # 諸経費 約12%、小計を1万円単位に切り捨て
s += it("諸経費", "", 1, "式", SUB - NET, f"約12%（{(SUB - NET) / NET * 100:.2f}%）小計を1万円単位に")
assert s == SUB

data = {"header": {"name": "方県小学校グラウンド照明設備修繕", "client": "岐阜市長　柴橋正直", "honorific": "御中",
                   "date": "2026-12-01", "staff": "河口", "no": ""},
        "place": "方県小学校", "validity": "発行日より1ヶ月", "remarks": "", "notes": [],
        "addrKind": "public", "taxMode": "in", "taxRate": 10, "rows": rows}
root = "/home/user/kd-mitsumori"
fname = "方県小学校_グラウンド照明設備修繕"; qname = "hokata-ground-led"
json.dump(data, open(f"{root}/見積/見積_{fname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(data, open(f"{root}/q/{qname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
url = "https://kd-mitsumori.pages.dev/#import=" + base64.urlsafe_b64encode(payload.encode()).decode().rstrip("=")
open(f"{root}/見積/取込リンク_{fname}.txt", "w").write(url + f"\nhttps://kd-mitsumori.pages.dev/#q={qname}\n")
for r in rows:
    print(f"  {(r['name']+' '+r['spec'])[:30]:32}{r['qty']:>3}{r['unit']}{r['price']:>9,}{r['qty']*r['price']:>10,}  {r['note']}")
print(f"小計 {SUB:,}／消費税 {jsround(SUB*0.1):,}／合計（税込）{SUB + jsround(SUB*0.1):,}")
