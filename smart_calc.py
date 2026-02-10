import csv
from datetime import date

worker = input("Worker name: ")
sales = float(input("Total sales today (KES): "))
rate = float(input("Commission rate (%): "))
paid = float(input("Amount you paid her today: "))

commission = round(sales * rate / 100, 2)

# Load balances
balances = {}
try:
    with open("balances.csv", "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            balances[row["worker"]] = float(row["balance"])
except:
    pass

old_balance = balances.get(worker, 0)

new_balance = round(old_balance + paid - commission, 2)
balances[worker] = new_balance

# Save balances
with open("balances.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["worker","balance"])
    for k,v in balances.items():
        writer.writerow([k,v])

print("\n--- SUMMARY ---")
print("Sales:", sales)
print("Commission due:", commission)
print("Paid:", paid)

if new_balance > 0:
    print("Worker owes you:", new_balance)
elif new_balance < 0:
    print("You owe worker:", abs(new_balance))
else:
    print("All balanced")

# Save to receipts
fname = f"receipts/{worker}_{date.today()}.txt"
with open(fname,"w") as f:
    f.write(f"Worker: {worker}\nSales: {sales}\nCommission: {commission}\nPaid: {paid}\nBalance: {new_balance}\nDate: {date.today()}")

print("Saved to", fname)
