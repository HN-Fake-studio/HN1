import json, datetime

items = json.load(open("products.json", encoding="utf-8"))
cards = ""
for p in items:
    cards += f'''
    <div class="card">
      {("<img src=\"" + p["img"] + "\" alt=\"" + p["name"] + "\">") if p["img"] else ""}
      <h3>{p["name"]}</h3>
      <p>{p["price"]} บาท</p>
      <a href="{p["link"]}" rel="sponsored nofollow">ดูสินค้า</a>
    </div>'''

html = f'''<!doctype html><html lang="th"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ดีลแนะนำ</title>
<style>
body{{font-family:sans-serif;max-width:900px;margin:auto;padding:12px}}
.card{{border:1px solid #ddd;border-radius:8px;padding:10px;margin:10px 0}}
.card img{{max-width:100%}}
</style></head><body>
<h1>ดีลแนะนำประจำวัน</h1>
<p>อัปเดต {datetime.date.today()}</p>
<p><small>เว็บนี้มีลิงก์ affiliate ผมอาจได้ค่าคอมมิชชั่นโดยที่คุณไม่เสียค่าใช้จ่ายเพิ่ม</small></p>
{cards}
</body></html>'''
open("index.html", "w", encoding="utf-8").write(html)
