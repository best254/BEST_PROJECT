import re

print("\n=== IBRAHIM MONEY TRACKER ===\n")

keywords = ["ibrahim", "mohamed", "9786700"]

with open("mpesa.txt", "r", encoding="utf-8", errors="ignore") as f:
    lines = f.readlines()

matches = []
total = 0

for line in lines:
    lower = line.lower()
    if any(k in lower for k in keywords):
        # only take money out transactions
        if "sent" in lower or "paid" in lower or "transfer" in lower or "till" in lower:
            matches.append(line)

            # Extract amount
            numbers = re.findall(r"\d{1,3}(?:,\d{3})*(?:\.\d+)?", line)
            if numbers:
                amount = float(numbers[-1].replace(",", ""))
                total += amount

if not matches:
    print("❌ No payments found for Ibrahim.")
    exit()

print("📄 ALL PAYMENTS TO IBRAHIM:\n")

for m in matches:
    print(m.strip())

print("\n💰 TOTAL SENT TO IBRAHIM: KES", total)
