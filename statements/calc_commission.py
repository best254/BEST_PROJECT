worker_name = "Girl"
total_sales = 450     # change to the total from M-PESA
commission_rate = 30  # percent
paid = 300            # amount you already gave

commission = total_sales * (commission_rate / 100)
profit = total_sales - commission
overpaid = paid - commission

print(f"Worker name: {worker_name}")
print(f"Total sales today (KES): {total_sales}")
print(f"Commission rate (%): {commission_rate}")
print("--- SUMMARY ---")
print(f"Worker pay: {commission}")
print(f"Your profit: {profit}")
print(f"Overpaid: {overpaid if overpaid>0 else 0}")
print(f"Underpaid: {-overpaid if overpaid<0 else 0}")
