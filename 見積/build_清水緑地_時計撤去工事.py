# -*- coding: utf-8 -*-
"""時計撤去工事（清水緑地）（岐阜市長 柴橋正直 様）R8.12.7
   Kの指示：参考見積（No.260930 R8.9.30 照明灯撤去工事 加納公園：処分費及び運搬費 5,200／埋戻し費 8,000／
     電工 1人 28,200／高所作業車 1日 15,000／諸経費 8,600、計 65,000、税込 71,500）を見て作る。宛名は同じ。
     工事名 時計撤去工事、場所 清水緑地。電気式の時計なので電源ケーブルの撤去もある。
     市の依頼：時計本体を支柱ごと撤去、基礎ブロックも撤去、撤去後の地面を周囲と同程度に整地。
   写真：支柱 約4ｍの上に両面時計、基礎は丸いコンクリートブロック（地際 φ約50cm）。
   参考：同じファイルの請求書（No.260724 時計撤去作業 加納公園）は 電工 2.5人×28,200。
   単価（★は概算）：電工 28,200・普通作業員 25,400（R8 公共工事設計労務単価、参考見積と同じ考え方）。
     電工 2人（時計・支柱の撤去、電源ケーブルの撤去・端末処理）、普通作業員 1人（基礎ブロックの掘削・撤去、埋戻し・整地）。
     クレーン付トラック ★25,000（支柱ごと・基礎ブロックを吊り上げて積込み。支柱ごと吊るので高所作業車は使わない）。
     処分費及び運搬費 ★15,000（時計本体・支柱・基礎ブロック・電源ケーブル）、埋戻し・整地費 ★10,000（参考見積の埋戻し費 8,000＋整地）。
   諸経費：参考見積と同じく 約15%（8,600／56,400）、計を 1,000円単位に切り捨て。税込表示。
"""
import json, base64, math

def jsround(x): return math.floor(x + 0.5)

rows = []
def it(name, spec, qty, unit, price, note=""):
    rows.append({"name": name, "spec": spec, "qty": qty, "unit": unit, "price": int(price), "note": note})
    return qty * int(price)

s = 0
s += it("処分費及び運搬費", "時計本体・支柱・基礎ブロック・電源ケーブル", 1, "式", 15_000, "★概算（参考見積は照明灯 5,200）")
s += it("埋戻し・整地費", "周囲と同程度に整地", 1, "式", 10_000, "★参考見積の埋戻し費 8,000＋整地")
s += it("電工", "時計・支柱撤去、電源ケーブル撤去", 2, "人", 28_200, "R8 労務単価（参考見積と同じ）")
s += it("普通作業員", "基礎ブロック撤去・埋戻し・整地", 1, "人", 25_400, "R8 労務単価")
s += it("クレーン付トラック", "", 1, "日", 25_000, "★支柱ごと・基礎ブロックを吊り上げて積込み（高所作業車は使わない）")
SUB = s
RATE = 15.0
k_raw = jsround(SUB * RATE / 100)
TOTAL = (SUB + k_raw) // 1000 * 1000                   # 計（税抜）を1,000円単位に切り捨て
rows.append({"name": "諸経費", "rate": RATE, "adj": TOTAL - SUB - k_raw})

data = {"header": {"name": "時計撤去工事", "client": "岐阜市長　柴橋正直", "honorific": "様",
                   "date": "2026-12-07", "staff": "河口", "no": ""},
        "place": "清水緑地", "validity": "発行日より1ヶ月", "remarks": "",
        "notes": ["時計本体を支柱ごと撤去し、基礎ブロックも撤去のうえ、周囲と同程度に整地します",
                  "検査時期：発注者が給付を終了した旨の通知を受けた日から10日以内",
                  "支払時期：発注者が適法な支払請求を受けた日から30日以内"],
        "addrKind": "public", "taxMode": "in", "taxRate": 10, "rows": rows}
root = "/home/user/kd-mitsumori"
fname = "清水緑地_時計撤去工事"; qname = "shimizu-tokei-tekkyo"
json.dump(data, open(f"{root}/見積/見積_{fname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(data, open(f"{root}/q/{qname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
url = "https://kd-mitsumori.pages.dev/#import=" + base64.urlsafe_b64encode(payload.encode()).decode().rstrip("=")
open(f"{root}/見積/取込リンク_{fname}.txt", "w").write(url + f"\nhttps://kd-mitsumori.pages.dev/#q={qname}\n")
for r in rows:
    if "qty" in r: print(f"  {(r['name']+' '+r['spec'])[:30]:32}{r['qty']:>3}{r['unit']}{r['price']:>8,}{r['qty']*r['price']:>9,}  {r['note']}")
tax = jsround(TOTAL * 0.1)
print(f"小計 {SUB:,}／諸経費 {TOTAL - SUB:,}（15%={k_raw:,}）／計（税抜）{TOTAL:,}／消費税 {tax:,}／合計（税込）{TOTAL + tax:,}")
