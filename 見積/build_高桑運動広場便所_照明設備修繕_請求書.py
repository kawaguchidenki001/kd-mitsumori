# -*- coding: utf-8 -*-
"""高桑運動広場便所　照明設備修繕　請求書（岐阜市長 柴橋正直 様）R8.12.14
   Kの指示：見積書（R8.12.1 No.261119、税込 187,000）の請求書を作る。
   内容・金額は見積と同じ（q/takakuwa-toilet-led.json をそのまま使う）。No は見積の No.261119、見積日 12/1 はそのまま、請求日 12/14。
   請求書は KD見積アプリの「請求書PDF」で出す（様式 template_invoice.xlsx：修繕名・修繕場所、登録番号・振込先は自社設定から入る）。
"""
import json, base64
root = "/home/user/kd-mitsumori"
d = json.load(open(f"{root}/q/takakuwa-toilet-led.json", encoding="utf-8"))
# R8.12.14 KD見積 v3.30.0：請求日（invDate）を見積日と別に持つ。見積日（12/1）はそのまま、請求書PDFは請求日で出る。
#   これで保存しても見積はそのまま残る（同じ見積No 261119 の1件に、見積と請求日が入る）。
d["header"]["no"] = "261119"
d["header"]["invDate"] = "2026-12-14"
qname = "takakuwa-toilet-led-inv"; fname = "高桑運動広場便所_照明設備修繕_請求書"
json.dump(d, open(f"{root}/見積/{fname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(d, open(f"{root}/q/{qname}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
payload = json.dumps(d, ensure_ascii=False, separators=(",", ":"))
url = "https://kd-mitsumori.pages.dev/#import=" + base64.urlsafe_b64encode(payload.encode()).decode().rstrip("=")
open(f"{root}/見積/取込リンク_{fname}.txt", "w").write(url + f"\nhttps://kd-mitsumori.pages.dev/#q={qname}\n")
print(d["header"], sum(r["qty"]*r["price"] for r in d["rows"] if "qty" in r))
