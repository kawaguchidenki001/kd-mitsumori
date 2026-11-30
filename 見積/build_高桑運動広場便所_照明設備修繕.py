# -*- coding: utf-8 -*-
"""高桑運動広場便所 照明設備修繕（岐阜市長 柴橋正直 様）R8.12.1
   依頼：市民スポーツ課（R8.11.26 FAX）「高桑運動広場の便所の照明設備について、現場確認の上、LEDへ変えるお見積り」。
   Kの指示：富永電機の見積（No.1130 R8.11.30「高桑グランド便所」）の 1 と 3 のみ（2 は不要）。
     1：V形 防水 2500lm ランプ取替可能型 NNFW41001LE9 ×4（定価39,200・NET 9,800/台）＋ LDL40SN1925K ×4（定価16,500・NET 4,125/本）
     3：NNFW21825LE9 ×1（定価40,500・NET 17,415）＋ LDL20SN1112K ×1（定価14,500・NET 3,625）
     （2：20W形ウオールライト NNFW21800KLE9 は不要）
   宛名：同じ課の過去の見積（境川中学校 夜間照明 No.260909）と同じ書き方。自社住所は公共用。
   単価：器具・ランプ＝富永 NET÷0.8（粗利2割）。取替手間＝DB LED直付 防湿防雨形 40形（RP-4-22）・20形（RP-2-14）の
     労務費×1.5（経費込み）＋撤去費。撤去品処分費＝蛍光灯1本 1,000＋器具本体1台 500（R8.11.25 Kの指示と同じ）★既設は1灯と想定。
   雑材消耗品：雑材以外×1.03 を 1万円単位に切り捨てた額を小計に（Kの標準）。法定福利費 16.5%（100円単位切捨て）、
   諸経費 12%、計は 1,000円単位に切り捨て（諸経費の adj）。
"""
import json, base64, math

def jsround(x): return math.floor(x + 0.5)
def sig(v):
    v = float(v); step = max(10, 10 ** (int(math.floor(math.log10(v))) + 1 - 3))
    return int(math.floor(v / step + 0.5)) * step

rows = []
def it(name, spec, qty, unit, price, pl=0, note=""):
    rows.append({"name": name, "spec": spec, "qty": qty, "unit": unit, "price": int(price), "note": note, "pl": int(pl)})
    return qty * int(price)

s = 0
s += it("LED防水型照明器具", "NNFW41001LE9　40形 2500lm", 4, "台", sig(9_800 / 0.8), 0, "富永No.1130-1 定価39,200 NET9,800÷0.8")
s += it("直管LEDランプ", "LDL40SN1925K", 4, "本", sig(4_125 / 0.8), 0, "富永No.1130-1 定価16,500 NET4,125÷0.8")
s += it("LED防湿防雨型照明器具", "NNFW21825LE9　20形", 1, "台", sig(17_415 / 0.8), 0, "富永No.1130-3 定価40,500 NET17,415÷0.8")
s += it("直管LEDランプ", "LDL20SN1112K", 1, "本", sig(3_625 / 0.8), 0, "富永No.1130-3 定価14,500 NET3,625÷0.8")
# R8.11.30 Kの指示：照明器具取替は「取替工料 1式」に（40形4台・20形1台の手間をまとめる）
T40 = sig(5_020 * 1.5 + 2_210); T20 = sig(3_299 * 1.5 + 1_460)            # 9,740・6,410（DB 防湿防雨形 労務費×1.5＋撤去）
PL = 4 * (5_020 + jsround(2_210 * 2 / 3)) + (3_299 + jsround(1_460 * 2 / 3))
s += it("取替工料", "", 1, "式", sig(4 * T40 + T20), PL, f"40形 {T40:,}×4台＋20形 {T20:,}×1台（撤去・取付・結線）")
s += it("撤去品処分費", "", 1, "式", 5 * 1_000 + 5 * 500, 0, "★蛍光灯5本×1,000＋器具本体5台×500（既設は1灯と想定）")
others = s
SUB = int(others * 1.03) // 10_000 * 10_000            # Kの標準：雑材以外×1.03 を1万円単位に切り捨て
if SUB <= others:
    SUB = int(others * 1.03) // 1_000 * 1_000
ZAI = SUB - others
rows.append({"name": "雑材消耗品", "spec": "", "qty": 1, "unit": "式", "price": ZAI, "note": "小計の端数調整（Kの標準）", "pl": 0})
s += ZAI
assert s == SUB

labor = sum(r["qty"] * r["pl"] for r in rows)
w_raw = jsround(labor * 16.5 / 100); W_AMT = w_raw // 100 * 100
k_raw = jsround(SUB * 12 / 100)
TOTAL = (SUB + W_AMT + k_raw) // 10_000 * 10_000      # 税込表示なので計（税抜）を1万円単位に（税込も1,000円単位になる）
K_AMT = TOTAL - SUB - W_AMT
rows.append({"name": "法定福利費", "welfare": 16.5, "adj": W_AMT - w_raw})
rows.append({"name": "諸経費", "rate": 12.0, "adj": K_AMT - k_raw})

data = {"header": {"name": "高桑運動広場便所　照明設備修繕", "client": "岐阜市長　柴橋正直",   # R8.11.30 Kの指示（当初は 岐阜市 ぎふ魅力づくり推進部／市民スポーツ課 御中）
                   "honorific": "様", "date": "2026-12-01", "staff": "河口", "no": ""},   # 日付は Kの指示で R8.12.1
        "place": "高桑運動広場　便所", "validity": "発行日より1ヶ月", "remarks": "", "notes": [],
        "addrKind": "public", "taxMode": "in", "taxRate": 10, "rows": rows}   # R8.11.30 Kの指示：税込
root = "/home/user/kd-mitsumori"
fname = "高桑運動広場便所_照明設備修繕"; qname = "takakuwa-toilet-led"
json.dump(data, open(f"{root}/見積/見積_{fname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(data, open(f"{root}/q/{qname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
url = "https://kd-mitsumori.pages.dev/#import=" + base64.urlsafe_b64encode(payload.encode()).decode().rstrip("=")
open(f"{root}/見積/取込リンク_{fname}.txt", "w").write(url + f"\nhttps://kd-mitsumori.pages.dev/#q={qname}\n")
for r in rows:
    if "qty" in r: print(f"  {(r['name']+' '+r['spec'])[:38]:40}{r['qty']:>3}{r['unit']}{r['price']:>8,}{r['qty']*r['price']:>9,}  pl{r['pl']:>6}  {r['note']}")
print(f"小計 {SUB:,}／法定福利費 {W_AMT:,}（労務費 {labor:,}×16.5%={w_raw:,}）／諸経費 {K_AMT:,}（12%={k_raw:,}）／計（税抜）{TOTAL:,}／消費税 {jsround(TOTAL*0.1):,}／税込 {TOTAL+jsround(TOTAL*0.1):,}")
