import csv
from datetime import datetime

date = datetime.now().strftime("%Y-%m-%d")
worker = input("Worker name: ")
total = float(input("Total sales today (KES): "))
rate = float(input("Commission rate (%): "))

worker_pay = total * rate / 100
your_profit = total - worker_pay

with open("sales.csv", "a", newline="") as f:
    writer = csv.writer(f)
    writer.writerow([date, worker, total, rate, worker_pay, your_profit])

print("\n--- SUMMARY ---")
print("Worker pay:", worker_pay)
print("Your profit:", your_profit)
print("Saved to sales.csv")
