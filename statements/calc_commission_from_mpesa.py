import re

worker_name = "Girl"
commission_rate = 30  # percent

with open("mpesa.txt", "r") as f:
    mpesa_data = f.read()

# Extract deposits
deposits = re.findall(r"(?:Deposit of Funds|Paid In)\s.*?(\d{1,10}(?:\.\d{1,2})?)", mpesa_data)
deposits = [float(amount.replace(",", "")) for amount in deposits]

total_sales = sum(deposits)
commission = total_sales * (commission_rate / 100)
profit = total_sales - commission

paid = float(input(f"Enter amount already paid to {worker_name}: "))

overpaid = paid - commission
underpaid = -overpaid if overpaid < 0 else 0
overpaid = overpaid if overpaid > 0 else 0

print("\n--- COMMISSION SUMMARY ---")
print(f"Worker name: {worker_name}")
print(f"Total sales from statement: KES {total_sales:.2f}")
print(f"Commission rate: {commission_rate}%")
print(f"Worker pay: KES {commission:.2f}")
print(f"Profit: KES {profit:.2f}")
print(f"Overpaid: KES {overpaid:.2f}")
print(f"Underpaid: KES {underpaid:.2f}")
print("---------------------------\n")
