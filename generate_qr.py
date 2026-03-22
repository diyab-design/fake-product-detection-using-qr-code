import qrcode
import os

os.makedirs("static/qrcodes", exist_ok=True)

product_ids = [
    "VERDA001","VERDA002","VERDA003","VERDA004","VERDA005",
    "VERDA006","VERDA007","VERDA008","VERDA009","VERDA010"
]

for pid in product_ids:
    url = f"http://192.168.137.1:5000/scan/{pid}"
    img = qrcode.make(url)
    with open(f"static/qrcodes/{pid}.png", "wb") as f:
        img.save(f)
    print(f"✅ QR generated for {pid}")
    