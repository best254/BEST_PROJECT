import json
import re
from datetime import datetime

FILE = "data.json"

with open(FILE) as f:
    data = json.load(f)

print("Paste M-Pesa SMS:")
sms = input("> ")

amount = float(re.search(r"Ksh([\d\.]+)", sms).group(1))
name = re.search(r"from ([A-Z ]+)", sms).group(1).strip()
phone = re.search(r"(\d{10})", sms).group(1)
date = datetime.now().strftime("%Y-%m-%d %H:%M")

tx = {
    "id": f"MP{len(data['transactions'])+1}",
    "date": date,
    "item": "Sticker order",
    "category": "Stickers",
    "type": "sale",
    "mode": "mpesa",
    "customer": name,
    "phone": phone,
    "quantity": 1,
    "unit_price": amount,
    "amount": amount,
    "added_by": "Raddieh"
}

data["transactions"].append(tx)

with open(FILE, "w") as f:
    json.dump(data, f, indent=2)

print("M-Pesa sale recorded ✅", amount, name)
