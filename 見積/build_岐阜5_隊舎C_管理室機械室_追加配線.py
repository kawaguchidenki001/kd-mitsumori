# -*- coding: utf-8 -*-
"""岐阜(5)空調設備の整備工事のうち 隊舎C 追加配線工事（戸島工業株式会社 御中）R8.12.17
   Kの指示：過去の見積（岐阜(5) R7.7.22 No.250727／岐阜(6)計装 R8.9.14 No.260912／岐阜(6)撤去・再取付 R8.11.26）を参考に、
     図面（隊舎C 自動制御設備 1階平面図 MD-7、A3 1/200、赤線・〇がKの書込み）を見て見積を作る。
   （１）隊舎C 管理室追加配線工事
     ・管理事務室の〇に支給品の端子台を取付。メタルモール立上げ、天井裏ころがしで外部へ出す。
     ・外部は G16（溶融亜鉛めっき）で配管（高さ 2FL）。機械室で建物内に入り E19 で配管。〇で立下げて空調機へ入る。
       ここまで CPEV-S 0.9-2P。両端は接続も行う。
     ・空調機から冷媒共巻きで外の〇（室外機）まで VCTF1.25-3C（Kのメモは「CTF1.25-3C」）。
   （２）隊舎C 機械室配線工事：EP31 4ｍ／VCTF0.75-3C 16ｍ／接続手間 1式／雑材 1式（Kの指示どおり）
   （１）（２）とも配管の支持材を計上する（Kの指示）。
   図面実測（PDF A3 1/200：1ｍ＝14.17pt、通り芯 6,000＝85pt で確認）：
     管理室〇→外壁（Y1）3.6ｍ／外部 G16：外壁出 0.6＋南面 30.0＋機械室側 0.6＝31.2ｍ／機械室 外壁→〇 8.9ｍ
     冷媒共巻ルート：空調機〇→屋外〇 14.8ｍ
   数量：平面実測＋立上り・立下り、×1.1（配管は×1.05）。
   単価：岐阜(6)計装 R8.9.14（EP19 露出 2,490 ほか）と複合単価DB（2026）。★は概算。
   高所作業車：外部 G16（2FL 高さ・約31ｍ）用。レンテック大敬の請求（NUL07 6.8ｍ クローラ：日極 10,000・サポート料 900/日・
     基本料 1,000・搬入 24,000・引上 24,000）で 2日＝70,800 → ×1.2 で 85,000。
   R8.12.17 Kの修正指示：摘要の「結線・確認」「6.8ｍ クローラ 2日 搬入・搬出共」「GP16・EP19用 サドル・アンカー・スペーサー共」
     「GP16・EP19・MM1」「EP31用 サドル・アンカー共」を削除（行は残す）。端子台取付→接続箱取付 12,000。
     （２）の「雑材」は「雑材消耗品」に統一。全体を1.1倍に（各単価×1.1 を3桁に丸め。Kが指定した接続箱 12,000 はそのまま）。
   R8.12.17 Kの修正指示（2）：高所作業車 30,000。分類名「管理室追加配線工事」→「管理室～機械室配線工事」、
     「機械室配線工事」→「機械室内配線工事」。GP16 の「（屋外 2FL）」削除。「空調機側」→「エアハン側」。注記「はつり工事は含みません」削除。
   経費：雑材消耗品（Kの標準：雑材以外×1.03 を1万円単位に切捨て）、法定福利費＝労務費×16.5%（100円単位切捨て）、
     諸経費 12%（岐阜(6)計装 R8.9.14 と同じ）、計を1,000円単位に切捨て。
"""
import json, base64, math

def jsround(x): return math.floor(x + 0.5)
def sig(v):
    v = float(v)
    if v <= 0: return 0
    step = max(10, 10 ** (int(math.floor(math.log10(v))) + 1 - 3))
    return int(math.floor(v / step + 0.5)) * step

rows = []
def cat(n): rows.append({"type": "cat", "name": n})
FACTOR = 1.1                       # R8.12.17 Kの指示：全体を1.1倍
def it(name, spec, qty, unit, price, lr, note="", fixed=False):
    if not fixed:
        note = f"{note}（元 {int(price):,}×1.1）"
        price = sig(price * FACTOR)
    price = int(price)
    rows.append({"name": name, "spec": spec, "qty": qty, "unit": unit, "price": price, "note": note, "pl": jsround(price * lr)})
    return qty * price
def up(x, f=1.1): return math.ceil(x * f)

# 実測（ｍ）
KANRI_IN = 3.6                     # 管理室〇→外壁（天井裏ころがし）
EXT = 0.6 + 30.0 + 0.6             # 外部 G16
KIKAI = 8.9                        # 機械室 外壁→〇
MOLD = 1.5                         # 端子台→天井（メタルモール立上げ）
DROP = 2.5                         # 機械室〇 立下げ→空調機
REI = 14.8 + 3.0                   # 冷媒共巻：平面＋立上り・立下り

s = 0
cat("（１）隊舎C 管理室～機械室配線工事")
s += it("接続箱取付", "支給品", 1, "個", 12_000, 0.9, "R8.12.17 Kの指示 12,000（元 端子台取付 4,500）", fixed=True)
s += it("1種金属線ぴ(MM1)", "A型　立上げ", math.ceil(MOLD + 0.5), "ｍ", 3_680, 0.54, f"DB MM1 A型 3,680。端子台→天井 {MOLD}ｍ＋端末")
s += it("ケーブル", "CPEV-S0.9-2P　天井ころがし", up(KANRI_IN + 1.0), "ｍ", 870, 0.44, f"★DB HP-S0.9-2P 二重天井内 940 から。管理室 {KANRI_IN}ｍ＋天井→外壁貫通 1.0")
s += it("ケーブル", "CPEV-S0.9-2P　管内", up(MOLD + EXT + KIKAI + DROP), "ｍ", 1_000, 0.5, f"★DB FCPEV-S0.9-3P 管内 1,140 から。モール {MOLD}＋外部 {EXT:.1f}＋機械室 {KIKAI}＋立下げ {DROP}")
s += it("電線管", "GP16　溶融亜鉛めっき　露出", up(EXT, 1.05), "ｍ", 3_650, 0.56, f"DB GP-16 溶融亜鉛めっき 露出 3,650。外部 {EXT:.1f}ｍ")
s += it("電線管", "EP19　露出（機械室）", up(KIKAI + DROP), "ｍ", 2_490, 0.57, f"岐阜(6) R8.9.14 と同じ（DB EP-19 露出 2,490）。{KIKAI}＋立下げ {DROP}")
n_g = math.ceil(up(EXT, 1.05) / 2.0) + 1; n_e = math.ceil(up(KIKAI + DROP) / 1.5) + 1
s += it("配管支持材", "", 1, "式", sig(n_g * 1_200 + n_e * 900), 0.6,
        f"★GP16 約2ｍ毎 {n_g}箇所×1,200（屋外）＋EP19 約1.5ｍ毎 {n_e}箇所×900")
s += it("電線管付属品", "", 1, "式", 10_000, 0.3, "★エントランスキャップ・ノーマル・カップリング・コネクタ・モール付属品（岐阜(6) R8.9.14 は E19 30ｍで 12,000）")
s += it("接続手間", "CPEV-S　両端（接続箱側・エアハン側）", 1, "式", 12_000, 0.9, "★Kの指示：両端は接続も行う")
s += it("ケーブル", "VCTF1.25sq-3C　冷媒共巻（空調機→室外機）", up(REI), "ｍ", 870, 0.55, f"★DB CVV1.25-3C 管内 870 で代用。平面 14.8＋立上り・立下り 3.0")
s += it("高所作業車", "", 1, "式", 30_000, 0.0, "R8.12.17 Kの指示 30,000（元 85,000×1.1＝93,500。レンテック大敬 NUL07 2日 原価70,800）", fixed=True)
ZAI_ROW = len(rows)                # （１）の雑材消耗品はここに入れる（端数調整）

cat("（２）隊舎C 機械室内配線工事")
s += it("電線管", "EP31　露出", 4, "ｍ", 4_350, 0.55, "Kの指示 4ｍ。DB EP-31 露出 4,350")
s += it("配管支持材", "", 1, "式", 3_000, 0.6, "★約1.5ｍ毎 3箇所×1,000")
s += it("ケーブル", "VCTF0.75sq-3C　管内", 16, "ｍ", 800, 0.55, "Kの指示 16ｍ。★DB MVVS0.75-3C 管内 850 から")
s += it("接続手間", "", 1, "式", 8_000, 0.9, "Kの指示 1式。★")
s += it("雑材消耗品", "", 1, "式", 3_000, 0.0, "Kの指示 1式。★")

others = s
SUB = int(others * 1.03) // 10_000 * 10_000
if SUB <= others: SUB = int(others * 1.03) // 1_000 * 1_000
ZAI = SUB - others
rows.insert(ZAI_ROW, {"name": "雑材消耗品", "spec": "", "qty": 1, "unit": "式", "price": ZAI,
                      "note": "端数調整（Kの標準：雑材以外×1.03 を1万円単位に切捨て）", "pl": 0})
labor = sum(r["qty"] * r.get("pl", 0) for r in rows if "qty" in r)
w_raw = jsround(labor * 16.5 / 100); W_AMT = w_raw // 100 * 100
K_RATE = 12.0
k_raw = jsround(SUB * K_RATE / 100)
TOTAL = (SUB + W_AMT + k_raw) // 1000 * 1000
K_AMT = TOTAL - SUB - W_AMT
cat("経　費")
rows.append({"name": "法定福利費", "welfare": 16.5, "adj": W_AMT - w_raw})
rows.append({"name": "諸経費", "rate": K_RATE, "adj": K_AMT - k_raw})

data = {"header": {"name": "岐阜(5)空調設備の整備工事のうち　隊舎C 追加配線工事", "client": "戸島工業株式会社", "honorific": "御中",
                   "date": "2026-12-17", "staff": "河口", "no": ""},
        "place": "", "validity": "発行日より1ヶ月", "remarks": "",
        "notes": [],
        "onePage": True,                                 # R8.12.17 Kの指示：1枚の用紙に
        "taxMode": "ex", "taxRate": 10, "rows": rows}
root = "/home/user/kd-mitsumori"
fname = "岐阜5_隊舎C_管理室機械室_追加配線"; qname = "gifu5-taisha-c-tsuika"
json.dump(data, open(f"{root}/見積/見積_{fname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(data, open(f"{root}/q/{qname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
url = "https://kd-mitsumori.pages.dev/#import=" + base64.urlsafe_b64encode(payload.encode()).decode().rstrip("=")
open(f"{root}/見積/取込リンク_{fname}.txt", "w").write(url + f"\nhttps://kd-mitsumori.pages.dev/#q={qname}\n")

cur = None; tot = {}
for r in rows:
    if r.get("type") == "cat": cur = r["name"]; continue
    if "qty" in r:
        tot[cur] = tot.get(cur, 0) + r["qty"] * r["price"]
        print(f"  {(r['name']+' '+r['spec'])[:34]:36}{r['qty']:>4}{r['unit']:<2}{r['price']:>8,}{r['qty']*r['price']:>9,}  {r['note'][:50]}")
for k, v in tot.items(): print(f"{k:28}{v:>10,}")
print(f"小計 {SUB:,}（雑材消耗品 {ZAI:,}）／法定福利費 {W_AMT:,}（労務費 {labor:,}）／諸経費 {K_AMT:,}（12%={k_raw:,}）／計（税抜）{TOTAL:,}")
