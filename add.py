import json, os, re, subprocess, urllib.request as u
H = {"User-Agent": "Mozilla/5.0"}
def get(url):
    return u.urlopen(u.Request(url, headers=H), timeout=20)
link = input("ลิงก์ affiliate: ").strip()
name = price = img = ""
try:
    s, i = re.search(r"/(\d+)/(\d+)", get(link).geturl().split("?")[0]).groups()
    d = json.load(get(f"https://shopee.co.th/api/v4/item/get?itemid={i}&shopid={s}"))["data"]
    name = d["name"]; price = str(d["price"] // 100000)
    img = "https://down-th.img.susercontent.com/file/" + d["image"]
    print("ดึงข้อมูลสำเร็จ:", name)
except Exception as e:
    print("ดึงอัตโนมัติไม่ได้ (ปกติ Shopee บล็อก):", e)
name = name or input("ชื่อสินค้า: ").strip()
price = price or input("ราคา: ").strip()
if not img:
    import glob, shutil, time
    D = "/storage/emulated/0/Download"
    fs = [f for f in glob.glob(D + "/*") if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))]
    fs.sort(key=os.path.getmtime, reverse=True)
    fs = fs[:5]
    for n, f in enumerate(fs, 1):
        print(n, os.path.basename(f))
    if not fs:
        print("ไม่พบรูปใน Download (เช็กสิทธิ์ด้วย termux-setup-storage)")
    else:
        c = input("เลือกเลขรูป (Enter=1, 0=ไม่ใส่รูป): ").strip() or "1"
        if c.isdigit() and 1 <= int(c) <= len(fs):
            os.makedirs("images", exist_ok=True)
            ext = os.path.splitext(fs[int(c) - 1])[1].lower()
            img = f"images/{int(time.time())}{ext}"
            shutil.copy(fs[int(c) - 1], img)
desc = ""
try:
    key = open(os.path.expanduser("~/.gemini_key")).read().strip()
    q = f"เขียนคำอธิบายภาษาไทย 2 ประโยค บอกว่าสินค้านี้เหมาะกับใคร ห้ามแต่งสเปกที่ไม่รู้: {name}"
    body = json.dumps({"contents": [{"parts": [{"text": q}]}]}).encode()
    r = u.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent", body,
                  {"Content-Type": "application/json", "x-goog-api-key": key})
    desc = json.load(u.urlopen(r, timeout=60))["candidates"][0]["content"]["parts"][0]["text"].strip()
    print("คำอธิบาย:", desc)
except Exception as e:
    print("Gemini ไม่ทำงาน:", e)
items = json.load(open("products.json", encoding="utf-8")) if os.path.exists("products.json") else []
items.append({"name": name, "price": price, "img": img, "link": link, "desc": desc})
json.dump(items, open("products.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
subprocess.run("python gen.py && git add -A && git commit -m add && git push", shell=True)
