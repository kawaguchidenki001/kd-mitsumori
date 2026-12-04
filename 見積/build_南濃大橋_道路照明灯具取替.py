# -*- coding: utf-8 -*-
"""南濃大橋 道路照明灯具取替工事（9台・施工2日）岐阜土木事務所長 様　R8.12.4
   Kの指示：見積用 明細情報（南濃大橋 灯具取替 9台 v1.xlsx、作成 R8.12.4）の見積。
   対象：上流側 照明上-1〜-9（水銀灯300W → 岩崎電気 E71286ASAJ9/K07L）、片側交互通行・道路使用許可・高所作業車。
   施工箇所：羽島市桑原町大須地内（前回工事 南濃大橋照明施設補修工事 の工事履行報告書のとおり）。自社住所は公共用。
   書き方：材料費と労務費を分けて書く（建設業法20条1項の努力義務、明細情報の確認事項13）。
   単価（★は資料の参考値・概算で、見積が取れたら差し替える）：
     ・LED灯具 ★127,000：R6大阪国道 設計書（KCE070-2 同クラス）。電材店に見積（オープン価格）
     ・柱内配線 VCT2sq-3C 230/ｍ：DB 材料費（取付の歩掛にポール内配線の手間を含む）。117ｍ＝13ｍ×9本
     ・取付 16,900／撤去 8,450：歩掛（広島県 R7.8／大阪国道 R6）×R8 岐阜県 労務単価（電工28,200・普通作業員25,400）
     ・高所作業車 ★75,600/日：12,390円/h（R6大阪国道）×12.2h÷2日。回送 ★20,000
     ・交通誘導警備員 ★A 31,200・B 26,000：国交省試算の必要経費込みの参考値（労務単価 A21,100・B17,600）。Phewに見積
     ・規制車 ★15,000/台日・保安施設 ★20,000/日・工事情報看板 ★30,000・書類作成 ★30,000
     ・道路使用許可手数料 2,500（岐阜県警 R8.4.1以降）
     ・水銀ランプ収集運搬・処分 ★3,000/本、灯具・安定器・電線処分 ★30,000、運搬費 ★20,000
   変換アダプタ（R6大阪国道 19,580/組）は現地でアーム径を確認して要否を決めるため、明細に入れず付記に「必要な場合は別途」。
   雑材料：雑材以外×1.03 を 1万円単位に切り捨てた額を小計に（Kの標準）。法定福利費＝労務費×16.5%（100円単位切捨て）、
   諸経費 12%、計は 1,000円単位に切り捨て（諸経費の adj）。
"""
import json, base64, math

def jsround(x): return math.floor(x + 0.5)
def sig(v):
    v = float(v); step = max(10, 10 ** (int(math.floor(math.log10(v))) + 1 - 3))
    return int(math.floor(v / step + 0.5)) * step

N = 9
rows = []
def cat(n): rows.append({"type": "cat", "name": n})
def it(name, spec, qty, unit, price, note="", pl=0):
    rows.append({"name": name, "spec": spec, "qty": qty, "unit": unit, "price": int(price), "note": note, "pl": int(pl)})
    return qty * int(price)

TORI = sig(0.41 * 28_200 + 0.21 * 25_400)              # 16,896 → 16,900
TEKKYO = sig(0.205 * 28_200 + 0.105 * 25_400)          # 8,448 → 8,450
KOUSHO = sig(12_390 * 12.2 / 2)                        # 75,579 → 75,600

s = 0
cat("01 材料費")
s += it("LED道路照明器具", "E71286ASAJ9/K07L　アーム取付形", N, "台", 127_000, "★R6大阪国道 設計書（KCE070-2）。電材店に見積（オープン価格）")
s += it("柱内配線", "VCT 2sq-3C", 13 * N, "ｍ", 230, "DB VCT2sq-3C 材料費。1本 約13ｍ×9（既設線を使うなら不要）")
i_zai = len(rows); rows.append(None)                   # 雑材料（あとで端数調整の額を入れる）
cat("02 電工費")                                       # R8.12.4：分類名を「労務費」→「電工費」（取付・撤去の手間）
s += it("LED灯具取付", "柱内配線・結線・調整・測定・点灯確認共", N, "台", TORI, "電工0.41人＋普通作業員0.21人/台×R8労務単価", pl=TORI)
s += it("既設灯具撤去", "灯具・ランプ・安定器・柱内配線", N, "台", TEKKYO, "電工0.205人＋普通作業員0.105人/台×R8労務単価", pl=TEKKYO)
cat("03 機械器具費")
s += it("高所作業車", "トラック式バケット 12m級", 2, "日", KOUSHO, "★12,390円/h（R6大阪国道）×12.2h÷2日。レンタル会社に見積")
# R8.12.4 Kの指示：高所作業車 回送は不要（当初 20,000）
cat("04 交通対策費")
# R8.12.4 Kの指示：警備費用は Phew の見積（No.26090101 R8.9.1 南濃大橋照明施設補修工事 道路規制および交通誘導警備）を参考に。
#   片側交互通行規制（A1B5）1日 197,800＝誘導員A 23,000×1＋B 20,000×5＋規制車 20,000×2＋資機材 28,800＋移動車両費 6,000。×2日
s += it("交通誘導警備員A", "昼間", 2, "人日", 23_000, "Phew No.26090101 A 23,000（1名/日×2日）")
s += it("交通誘導警備員B", "昼間", 10, "人日", 20_000, "Phew No.26090101 B 20,000（5名/日×2日、A1B5の片側交互通行規制）")
s += it("規制車（標識車）", "", 4, "台日", 20_000, "Phew No.26090101 20,000（2台/日×2日）")
s += it("保安施設", "矢印板・カラーコーン・規制看板等", 2, "日", 28_800,
        "Phew No.26090101 資機材 クッションドラム10,000＋矢印板4,000＋コーン2,500＋3点セット2,000＋規制看板5,100＋ウェイト5,000＋台車200")
s += it("移動車両費", "", 2, "日", 6_000, "Phew No.26090101 3,000×2台")
s += it("準備工", "積込・解体", 1, "式", 18_000, "Phew No.26090101 準備工 18,000")
s += it("工事情報看板", "表示替え・設置・撤去", 1, "か所", 30_000, "★概算")
cat("05 諸手続費")
s += it("道路使用許可手数料", "岐阜県警", 1, "件", 2_500, "R8.4.1以降の申請")
s += it("書類作成", "道路使用許可・路上作業届", 1, "式", 30_000, "★概算（前回の図を流用）")
cat("06 産業廃棄物処理費")
s += it("水銀ランプ収集運搬・処分", "水銀灯300W", N, "本", 3_000, "★概算（水銀使用製品産業廃棄物）")
s += it("灯具・安定器・電線処分", "", 1, "式", 30_000, "★概算（安定器はPCBの確認後）")
cat("07 経費")
s += it("運搬費", "材料・撤去品", 1, "式", 20_000, "★概算")
others = s
SUB = int(others * 1.03) // 10_000 * 10_000            # Kの標準：雑材以外×1.03 を1万円単位に切り捨て
ZAI = SUB - others
rows[i_zai] = {"name": "雑材料", "spec": "圧着スリーブ・端子・テープ・結束材等", "qty": 1, "unit": "式", "price": ZAI,
               "note": "小計の端数調整（Kの標準：雑材以外×1.03 を1万円単位に切り捨て）", "pl": 0}
s += ZAI
assert s == SUB

labor = sum(r["qty"] * r["pl"] for r in rows if r and "pl" in r)
w_raw = jsround(labor * 16.5 / 100); W_AMT = w_raw // 100 * 100
K_RATE = 20.0                                          # R8.12.4 Kの指示：諸経費は2割（当初 12%）
k_raw = jsround(SUB * K_RATE / 100)
TOTAL = (SUB + W_AMT + k_raw) // 1000 * 1000
K_AMT = TOTAL - SUB - W_AMT
rows.append({"name": "法定福利費", "welfare": 16.5, "adj": W_AMT - w_raw})
rows.append({"name": "諸経費", "rate": K_RATE, "adj": K_AMT - k_raw})

data = {"header": {"name": "南濃大橋　道路照明灯具取替工事", "client": "岐阜土木事務所長", "honorific": "様",   # 宛名 R8.12.4 Kの指示
                   "date": "2026-12-04", "staff": "河口", "no": ""},
        "place": "羽島市桑原町大須地内（南濃大橋）", "validity": "発行日より1ヶ月", "remarks": "",
        "notes": ["灯具のアーム取付部が合わない場合の変換アダプタは別途です",
                  "交通規制は片側交互通行（2日間・平日昼間）を想定しています",
                  "既設安定器がPCB含有の場合の処分は別途協議とさせていただきます"],
        "addrKind": "public", "taxMode": "ex", "taxRate": 10, "rows": rows}
root = "/home/user/kd-mitsumori"
fname = "南濃大橋_道路照明灯具取替"; qname = "nannou-ohashi-led"
json.dump(data, open(f"{root}/見積/見積_{fname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(data, open(f"{root}/q/{qname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
url = "https://kd-mitsumori.pages.dev/#import=" + base64.urlsafe_b64encode(payload.encode()).decode().rstrip("=")
open(f"{root}/見積/取込リンク_{fname}.txt", "w").write(url + f"\nhttps://kd-mitsumori.pages.dev/#q={qname}\n")
for r in rows:
    if r.get("type") == "cat": print("【" + r["name"] + "】"); continue
    if "qty" in r: print(f"  {(r['name']+' '+r['spec'])[:34]:36}{r['qty']:>4}{r['unit']}{r['price']:>9,}{r['qty']*r['price']:>11,}  {r['note']}")
print(f"小計 {SUB:,}／法定福利費 {W_AMT:,}（労務費 {labor:,}×16.5%={w_raw:,}）／諸経費 {K_AMT:,}（20%={k_raw:,}）／計（税抜）{TOTAL:,}")
