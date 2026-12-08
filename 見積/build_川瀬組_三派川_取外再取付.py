# -*- coding: utf-8 -*-
"""国営公園三派川地区施設修繕工事　電気設備・火災報知・換気（管理棟 天井改修に伴う器具の取外再取付）
   株式会社川瀬組 御中　R8.12.8
   Kの指示：令和8年度 国営公園三派川地区施設修繕工事(建築の部) の入札資料（zip）から、電気設備・火災報知・換気工事の見積。
   資料：入札時積算数量書・別紙明細（建築の部）、改修電気設備平面図 E-01、改修機械設備平面図 M-01。
     別紙明細 00-0008 電灯分岐：ダウンライト 天井埋込形 φ150 ×2、FL40W×1 天井埋込形 ×3、非常用照明 天井埋込形 ×1、人感センサー 天井埋込形 ×3
     別紙明細 00-0009 拡声：スピーカ 天井埋込形 ×1
     別紙明細 00-0010 自動火災報知：感知器 スポット型 定温式 ×2
     別紙明細 00-0011 換気：換気扇 天井埋込形 ×1（M-01：天井換気扇 100φ、既存ダクト再利用）
     場所（E-01）：WC1（DL・人感・感知器 各1）、化粧室（DL・スピーカー・人感・感知器 各1）、廊下4（FL40W×1 3・人感 1）、事務室（非常用照明 1）
     E-01 注記：天井改修範囲器具は取外し再取付（配線既存再利用）。再取付器具は絶縁測定・清掃のうえ再取付。
   前回の見積：R8.7.11 No.260720（株式会社川瀬組 御中、202,000円。Google Drive「川瀬組　令和8年度　国営公園三派川地区施設修繕工事」）。
     同じ器具の取外再取付で、換気扇は入っていなかった。単価は前回のKの値をそのまま使う
     （撤去費＋取付労務 を100円に切上げ。感知器は火報の試験・警戒切替共で 30,000）。
     前回：小計 135,800／雑費 6,200／諸経費 60,000／合計 202,000（法定福利費なし）。
   今回：換気扇 取外再取付 8,200 を追加（DB 換気扇 15cm 撤去2,490＋取付5,640＝8,130 → 100円に切上げ。天井埋込形はDBに無く代用）。
     法定福利費（労務費×16.5%）を追加（入札の「適正な施工確保の費用」で法定福利費の明示が要るため）。
     諸経費は前回と同じ 60,000。雑費で計を1,000円単位に合わせる。
   1枚に収め、入札の科目（電灯・火災報知・拡声・換気）ごとに計を出す（onePage）。
"""
import json, base64, math

def jsround(x): return math.floor(x + 0.5)

rows = []
def cat(n): rows.append({"type": "cat", "name": n})
def it(name, spec, qty, unit, price, note=""):
    # 取外再取付は材料を使わないので、単価はすべて労務（pl＝単価）
    rows.append({"name": name, "spec": spec, "qty": qty, "unit": unit, "price": int(price), "note": note, "pl": int(price)})
    return qty * int(price)

s = 0
cat("01 電灯設備")
s += it("取外再取付　ダウンライト", "天井埋込　φ150", 2, "個", 8_500, "前回 R8.7.11 どおり（DB LRS1 撤去2,600＋取付5,894）。WC1・化粧室")
s += it("取外再取付　FL40W×1", "天井埋込", 3, "個", 7_400, "前回 R8.7.11 どおり（DB LRS6-2 撤去2,240＋取付5,076）。廊下4")
s += it("取外再取付　非常照明", "天井埋込", 1, "個", 8_500, "前回 R8.7.11 どおり（DB K1-LRS11 撤去2,600＋取付5,894）。事務室")
s += it("取外再取付　人感センサー", "天井埋込", 3, "個", 6_700, "前回 R8.7.11 どおり（DB 撤去2,030＋取付4,597）。WC1・化粧室・廊下4")
cat("02 火災報知設備")
s += it("取外再取付　感知器", "スポット型定温式", 2, "個", 30_000, "前回 R8.7.11 どおり（火報の試験・警戒切替共）。WC1・化粧室")
cat("03 拡声設備")
s += it("取外再取付　スピーカー", "天井埋込", 1, "個", 8_000, "前回 R8.7.11 どおり（DB 3W天井埋込 撤去2,430＋取付5,499）。化粧室")
cat("04 換気設備")
s += it("取外再取付　換気扇", "天井埋込　φ100", 1, "台", 8_200, "今回追加。DB 換気扇15cmで代用（撤去2,490＋取付5,640＝8,130）。既存ダクト再利用")
others = s

labor = sum(r["qty"] * r["pl"] for r in rows if "pl" in r)
w_raw = jsround(labor * 16.5 / 100); W_AMT = w_raw // 100 * 100
K_AMT = 60_000                                          # 諸経費は前回（R8.7.11）と同じ
# 雑費：Kの標準（雑費以外×1.03 を1万円単位に切捨て。小計以下になるときは1,000円単位）で小計を決め、
#       小計＋法定福利費＋諸経費 が1,000円単位になるよう雑費で合わせる
SUB = int(others * 1.03) // 10_000 * 10_000
if SUB <= others: SUB = int(others * 1.03) // 1_000 * 1_000
TOTAL = (SUB + W_AMT + K_AMT) // 1000 * 1000
SUB = TOTAL - W_AMT - K_AMT
ZAI = SUB - others
assert ZAI >= others * 0.01, ZAI
cat("　")                                              # 見出し・計を出さない分類（雑費を科目の外に置く）
rows.append({"name": "雑費", "spec": "", "qty": 1, "unit": "式", "price": ZAI,
             "note": "端数調整（Kの標準：雑費以外×1.03 を切捨て、計が1,000円単位になるよう調整）", "pl": 0})
K_RATE = 40.0
k_raw = jsround(SUB * K_RATE / 100)
rows.append({"name": "法定福利費", "welfare": 16.5, "adj": W_AMT - w_raw})
rows.append({"name": "諸経費", "rate": K_RATE, "adj": K_AMT - k_raw})

data = {"header": {"name": "国営公園三派川地区施設修繕工事", "client": "株式会社川瀬組", "honorific": "御中",
                   "date": "2026-12-08", "staff": "河口", "no": "260720"},   # No は前回（R8.7.11）の見積
        "place": "愛知県一宮市光明寺字浦崎20番1 他（管理棟）", "validity": "発行日より1ヶ月", "remarks": "",
        "notes": [], "taxMode": "ex", "taxRate": 10, "onePage": True, "rows": rows}
root = "/home/user/kd-mitsumori"
fname = "川瀬組_三派川_取外再取付"; qname = "sanpa-torihazushi"
json.dump(data, open(f"{root}/見積/見積_{fname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(data, open(f"{root}/q/{qname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
url = "https://kd-mitsumori.pages.dev/#import=" + base64.urlsafe_b64encode(payload.encode()).decode().rstrip("=")
open(f"{root}/見積/取込リンク_{fname}.txt", "w").write(url + f"\nhttps://kd-mitsumori.pages.dev/#q={qname}\n")
for r in rows:
    if r.get("type") == "cat": print("【" + r["name"] + "】"); continue
    if "qty" in r: print(f"  {(r['name']+' '+r['spec'])[:30]:32}{r['qty']:>4}{r['unit']}{r['price']:>9,}{r['qty']*r['price']:>10,}  {r['note']}")
print(f"雑費以外 {others:,}／小計 {SUB:,}（雑費 {ZAI:,}）／法定福利費 {W_AMT:,}（労務費 {labor:,}×16.5%={w_raw:,}）／諸経費 {K_AMT:,}／計（税抜）{TOTAL:,}")
