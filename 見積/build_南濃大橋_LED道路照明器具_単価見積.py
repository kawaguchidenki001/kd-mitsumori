# -*- coding: utf-8 -*-
"""南濃大橋　LED道路照明器具 単価見積（岐阜土木事務所長 様）R8.12.14
   Kの指示：大成商会（堀様）の見積・納期のメール（１.pdf R8.12.3、２.pdf R8.12.11）から単価見積を作る。納期も書く。
     岩崎は E71286ASAJ9/K07L で書き、納期は「在庫切れで4月初旬」と書く。単価は仕入れの1.2倍。
   仕入（大成商会 概算価格）：
     岩崎電気 E71286ASAJ9/K07L（安定器内蔵）＠105,000（メールでは在庫10台 → Kの指示で在庫切れ・4月初旬）
     パナソニック NYR30131LF9 ＠120,000（概算定価 262,000）在庫9台有、欠品時 実働20日程
     かがつう KLE-144-60L1-A-AM ＠185,000 納期 2.5ヵ月～3ヵ月
     因幡電機製作所 LW-6102D-A ＠118,000 納期 2月下旬
   単価＝仕入×1.2 を上3桁に丸める（Kの標準 sig）。因幡は 141,600 → 142,000。
   単価だけの見積なので、明細は ref 行（単価だけ出して金額欄は空欄）、unitPriceOnly で金額欄「単価見積」・合計空欄（KD見積 v3.29.0）。
"""
import json, base64, math

def sig(v):
    v = float(v); step = max(10, 10 ** (int(math.floor(math.log10(v))) + 1 - 3))
    return int(math.floor(v / step + 0.5)) * step

MULT = 1.2
ITEMS = [  # (メーカー 型番, 仕入, 納期, Kの指示の単価)
    ("岩崎電気　E71286ASAJ9/K07L", 105_000, "納期：在庫切れのため4月初旬", 148_000),     # R8.12.14 Kの指示 148,000（その前 126,000＝仕入×1.2）
    ("パナソニック　NYR30131LF9", 120_000, "納期：在庫あり（欠品時は実働20日程度）", None),
    ("かがつう　KLE-144-60L1-A-AM", 185_000, "納期：2.5ヵ月～3ヵ月", None),
    ("因幡電機製作所　LW-6102D-A", 118_000, "納期：2月下旬", 163_000),              # R8.12.14 Kの指示 163,000（その前 142,000＝仕入×1.2）
]
rows = []
for spec, net, nouki, fix in ITEMS:
    rows.append({"name": "LED道路照明器具", "spec": spec, "qty": 1, "unit": "台", "price": fix or sig(net * MULT),
                 "note": (f"Kの指示 {fix:,}（大成商会 仕入 {net:,}）" if fix else f"大成商会 仕入 {net:,}×1.2"), "ref": True})
    rows.append({"name": "　" + nouki, "spec": "", "qty": "", "unit": "", "price": 0, "note": "", "ref": True})

data = {"header": {"name": "南濃大橋　LED道路照明器具 単価見積", "client": "岐阜土木事務所長　広瀬　隆男", "honorific": "様",
                   "date": "2026-12-14", "staff": "河口", "no": "261218"},
        "place": "羽島市桑原町大須地内（南濃大橋）", "validity": "発行日より1ヶ月", "remarks": "",
        "notes": ["単価は器具1台あたり（器具のみ・取付費は含みません）", "納期は令和8年12月14日現在のメーカー回答です（在庫は変動します）"],
        "addrKind": "public", "taxMode": "ex", "taxRate": 10, "unitPriceOnly": True, "rows": rows}
root = "/home/user/kd-mitsumori"
fname = "南濃大橋_LED道路照明器具_単価見積"; qname = "nannou-led-tanka"
json.dump(data, open(f"{root}/見積/見積_{fname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(data, open(f"{root}/q/{qname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
url = "https://kd-mitsumori.pages.dev/#import=" + base64.urlsafe_b64encode(payload.encode()).decode().rstrip("=")
open(f"{root}/見積/取込リンク_{fname}.txt", "w").write(url + f"\nhttps://kd-mitsumori.pages.dev/#q={qname}\n")
for r in rows:
    print(f"  {r['name']} {r['spec']}  {r['qty']}{r['unit']}  {r['price']:,}  {r['note']}" if r['price'] else "    " + r['name'])
