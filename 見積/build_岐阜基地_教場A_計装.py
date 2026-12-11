# -*- coding: utf-8 -*-
"""岐阜（６）空調改修等機械工事のうち 計装工事（全熱交換器リモコン配線・取付）
   航空自衛隊岐阜基地　教場Ａ（教育講堂）／近畿中部防衛局調達部

対象の根拠：ＭＤ－１５の注記「※全熱交換器のリモコン配線工事は本工事とする。」
数量の根拠：ＭＤ－１３「換気設備機器表」の全熱交換器（ＨＥＵ）台数。
  付属品欄に「コントロールスイッチ」があるのは全熱交換器のみで、排気ファン（ＦＥ）には無い。

  1階 ＨＥＵ1-1(2) 1-2(1) 1-3(1) 1-4(3) 1-5(1) 1-6(1) 1-7(1) ＝10台
  2階 ＨＥＵ2-1(1) 2-2(1) 2-3(1) 2-4(1) 2-5(1) 2-6(1) 2-7(2) 2-8(1) 2-9(2) ＝11台
  3階 ＨＥＵ3-1(1) 3-2(1) 3-3(1) 3-4(2) ＝5台
  合計26台。付属品は機器1台ごとと読み、リモコンも26個とする。

配線長：機器（天井内）→ 室出入口の壁（Ｈ＝1.2m）まで。
  Ｙ方向スパン7,050／Ｘ方向5,800の室が主。水平7m＋立下げ1.5m＋余長1.5m＝10m／台。
  26台×10m＝260m。ＰＦ管は計上しない（転がし・ころがし配線）。

R8.12.12 改訂（Kの指示：計装工事の見積。給湯器・全熱交換器のリモコンの配線・接続・リモコン取付）
  図面一式（38枚）に ＭＤ－１８・１９「制御設備 平面図（改修）」があり、リモコン位置と配線ルートが描かれている。
  ・リモコン（Ｒ）：1階10・2階11・3階5＝26個（ＭＤ－１３の全熱交換器26台と一致）。
  ・配線の水平長（図上で室ごとに測った値、A3 1/200）：1階 約75m・2階 約82m・3階 約37m＝約194m。
    立下げ・機器側余長 2.5m×26＝65m を加えて 約259m → 260m（R8.9.14 と同じ）。
  ・ＭＤ－１９ 注記2「リモコン取付ボックス及び立上げ配管工事は別途電気工事」→ 全熱交換器リモコンの取付は本体のみ（ボックスは別途）。
  ・給湯器（ＭＤ－２４）：ＨＷＧ－１ 2台（1階屋外）→ ＰＳ内を E19 で2階へ → 天井内転がし → 2階 男子・女子脱衣室のメインリモコン。
    E19 は 1台あたり ＰＳ立上り約6m＋前後の横引き約2m＝8m → 2台で16m（R8.9.14 は30m）。
    リモコンコードは E19 8m＋転がし約5m＋立下げ・余長3m＝16m → 2台で 約35m（R8.9.14 は50m）。
  ・雑材消耗品は Kの標準（雑材以外×1.03 を1万円単位に切捨て）に変更（R8.9.14 は小計600,000に固定）。
"""
import json, base64, math, os

def jsround(x): return math.floor(x + 0.5)
def sig(v):
    """単価の丸め：四捨五入で上3桁、最小単位は10円（1円単位は出さない）
       例 12,345→12,300／951→950／995→1,000／55→60"""
    v = float(v)
    if v <= 0: return 0
    step = 10 ** (int(math.floor(math.log10(v))) + 1 - 3)
    if step < 10: step = 10
    n = int(math.floor(v / step + 0.5))
    return (n if n >= 1 else 1) * step

# 複合単価（公共建築工事標準単価）
CEE_P, CEE_T = 930, 508        # EM-CEE 1.25mm2-2C（ＰＦ管は無し）
E19_P, E19_T = 2490, 1410      # EP-19（Ｅ１９ ねじなし電線管）露出
PB_P, PB_T = 17500, 7050       # プルボックス SS200×200×100（SUS製は材料3倍で加算）
L_M = 260                      # 全熱交換器リモコン配線
HWG_M, HWG_E19 = 35, 16        # 給湯器リモコンコード／同 配管（Ｅ１９）（R8.12.11 実測。R8.9.14 は 50, 30）

rows = []
def it(name, spec, qty, unit, price, pl=0.0, note=""):
    r = {"name": name, "spec": spec, "qty": qty, "unit": unit, "price": int(price), "note": note}
    if pl: r["pl"] = int(round(pl))
    rows.append(r)
    return qty * int(price)

TORITSUKE = sig(4500)                            # 全熱交換器リモコン取付（全額労務）
sub = 0
# --- 全熱交換器（ＭＤ－１５の注記「全熱交換器のリモコン配線工事は本工事とする」）---
sub += it("リモコン配線", "ＥＭ－ＣＥＥ１.２５sq－２Ｃ", L_M, "m", CEE_P, CEE_T, "複合単価。ＭＤ－１８・１９ 水平約194m＋立下げ・余長65m")
sub += it("リモコン取付", "全熱交換器用（機器付属品）", 26, "個", TORITSUKE, TORITSUKE, "ＭＤ－１８・１９ Ｒ 26個。ボックス・立上げ配管は別途電気工事（ＭＤ－１９ 注記2）")
# --- 給湯器（ＭＤ－２４。ＨＷＧ－１ 2台、メインリモコンは2階脱衣室に各1個）---
sub += it("リモコンコード配線", "給湯器用 ２芯", HWG_M, "m", CEE_P, CEE_T, "ＭＤ－２４")
sub += it("電線管", "Ｅ１９ 露出", HWG_E19, "m", E19_P, E19_T, "ＭＤ－２４")
sub += it("電線管付属品", "ノーマルベンド・コネクタ・ブッシング・カップリング共", 1, "式", 6_400, 3_700,
          "★Ｅ１９ 16m分（R8.9.14 の30m分 12,000 を長さで按分）")
sub += it("支持材", "サドル・振れ止め・吊りボルト・Ｃチャンネル共", 1, "式", 10_000, 6_000,
          "★Ｅ１９ 16m・プルボックス2箇所分（R8.9.14 は30m分 15,000）")
sub += it("プルボックス", "ＳＵＳ製 ２００×２００×１００", 2, "個", PB_P, PB_T, "★ＳＵＳ材料割増。ＭＤ－２４")
sub += it("給湯器メインリモコン 取付", "２ケ用スイッチボックス共", 2, "個", sig(5490 + 4000), 6800, "ＭＤ－２４")
sub += it("給湯器・リモコン 接続手間", "結線・動作確認 ２台分", 1, "式", 25_000, 25_000, "★推定")
SUB = int(sub * 1.03) // 10_000 * 10_000           # Kの標準：雑材以外×1.03 を1万円単位に切捨て（R8.12.11。R8.9.14 は小計600,000に固定）
ZATSU = SUB - sub
sub += it("雑材消耗品", "", 1, "式", ZATSU, 0, "小計を1万円単位にする端数調整（Kの標準）")

labor = sum(r["qty"] * r.get("pl", 0) for r in rows)
WELFARE, KEIHI = 16.5, 12.0
w_raw = jsround(labor * WELFARE / 100); w_amt = w_raw // 100 * 100                       # 法定福利費は100円単位切捨て（Kの標準）
k_raw = jsround(sub * KEIHI / 100)
TARGET = (sub + w_amt + k_raw) // 1000 * 1000    # 計（税抜）を1,000円単位（切捨て）
k_amt = TARGET - sub - w_amt
rows.append({"name": "法定福利費", "welfare": WELFARE, "adj": w_amt - w_raw})
rows.append({"name": "諸経費",     "rate": KEIHI,     "adj": k_amt - k_raw})

data = {"header": {"name": "岐阜（６）空調改修等機械工事のうち　計装工事",
                   "client": "戸島工業株式会社", "honorific": "御中",
                   "date": "2026-12-12", "staff": "河口", "no": "260912"},
        "place": "航空自衛隊岐阜基地　教場Ａ（教育講堂）",
        "remarks": "", "taxMode": "ex", "taxRate": 10, "rows": rows}

root = "/home/user/kd-mitsumori"
json.dump(data, open(root + "/見積/見積_岐阜基地_教場A_計装工事.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)

for r in rows:
    if "qty" not in r: continue
    print(f"  {(r['name']+'　'+r['spec']).strip()[:38]:40}{r['qty']:>5}{r['unit']:<3}{r['price']:>8,}{r['qty']*r['price']:>11,}")
tax = jsround(TARGET * 0.1)
print(f"\n{'小　計（純工事費）':20}{sub:>11,}")
print(f"{'法定福利費':20}{w_amt:>11,}   （労務費 {round(labor):,}×{WELFARE}%）")
print(f"{'諸経費':20}{k_amt:>11,}   （純工事費×{KEIHI}%＋端数調整）")
print(f"{'計（税抜）':20}{TARGET:>11,}\n{'消費税10%':20}{tax:>11,}\n{'合　計':20}{TARGET+tax:>11,}")
assert TARGET % 1000 == 0

payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
url = "https://kd-mitsumori.pages.dev/#import=" + \
      base64.urlsafe_b64encode(payload.encode()).decode().rstrip("=")
json.dump(data, open(root + "/q/gifu-keiso.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
open(root + "/見積/取込リンク_岐阜基地_教場A_計装.txt", "w").write(
    url + "\nhttps://kd-mitsumori.pages.dev/#q=gifu-keiso\n")
print("URL長", len(url))
