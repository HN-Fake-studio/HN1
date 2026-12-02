import json, datetime, html
items = json.load(open("products.json", encoding="utf-8"))
cards = ""
for p in items:
    n = html.escape(p["name"])
    im = f'<img src="{p["img"]}" alt="{n}">' if p.get("img") else ""
    d = f'<p>{html.escape(p["desc"])}</p>' if p.get("desc") else ""
    cards += f'<div class="card">{im}<h3>{n}</h3>{d}<p><b>{p["price"]} บาท</b></p><a href="{p["link"]}" rel="sponsored nofollow">ดูสินค้า</a></div>'
T = '''<!doctype html><html lang="th"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>ดีลแนะนำ</title>
<style>body{font-family:sans-serif;max-width:900px;margin:auto;padding:12px}
.card{border:1px solid #ddd;border-radius:8px;padding:10px;margin:10px 0}
.card img{max-width:100%}</style></head><body><h1>ดีลแนะนำประจำวัน</h1>
<p>อัปเดต @D</p><p><small>เว็บนี้มีลิงก์ affiliate ผมอาจได้ค่าคอมมิชชั่นโดยที่คุณไม่เสียค่าใช้จ่ายเพิ่ม</small></p>
@C</body></html>'''
open("index.html", "w", encoding="utf-8").write(T.replace("@D", str(datetime.date.today())).replace("@C", cards))
