import json, os, subprocess
F = "products.json"
def load():
    return json.load(open(F, encoding="utf-8")) if os.path.exists(F) else []
def save(items):
    json.dump(items, open(F, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
def show(items):
    if not items:
        print("(ยังไม่มีสินค้า)")
    for i, p in enumerate(items, 1):
        print(f'{i}. {p["name"]} - {p["price"]} บาท')
def publish():
    subprocess.run("python gen.py && git add -A && git commit -m update && git push", shell=True)
while True:
    items = load()
    print("\n1 เพิ่ม | 2 ดูรายการ | 3 ลบ | 4 อัปเดตเว็บ | 0 ออก")
    c = input("เลือก: ").strip()
    if c == "1":
        name = input("ชื่อสินค้า: ").strip()
        price = input("ราคา: ").strip()
        img = input("ลิงก์รูป (เว้นว่างได้): ").strip()
        link = input("ลิงก์ affiliate: ").strip()
        items.append({"name": name, "price": price, "img": img, "link": link})
        save(items)
        print("เพิ่มแล้ว")
    elif c == "2":
        show(items)
    elif c == "3":
        show(items)
        n = input("เลขที่จะลบ: ").strip()
        if n.isdigit() and 1 <= int(n) <= len(items):
            print("ลบ:", items.pop(int(n) - 1)["name"])
            save(items)
    elif c == "4":
        publish()
    elif c == "0":
        break
