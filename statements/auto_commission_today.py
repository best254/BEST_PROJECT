import glob
import os
import re
from datetime import date

# Config
worker_name = "Girl"
commission_rate = 30  # percent
downloads_folder = os.path.expanduser("~/storage/downloads")

# --- FIND THE LATEST PDF STATEMENT ---
statements = glob.glob(os.path.join(downloads_folder, "MPESA_Statement_*.pdf"))

if not statements:
    print("No PDF statements found in Downloads!")
    exit()

latest_statement = max(statements, key=os.path.getctime)

# --- CONVERT PDF TO TEXT ---
txt_file = latest_statement.replace(".pdf", ".txt")
os.system(f'pdftotext -upw 569734 "{latest_statement}" "{txt_file}"')

# --- READ TEXT FILE ---
with open(txt_file, "r", encoding="utf-8") as f:
    content = f.read()

# --- DETECT TODAY'S DEPOSITS ---
today_str = date.today().strftime("%d-%b-%Y")  # Adjust format if needed

matches = re.findall(
    rf"{today_str}.*?Deposit of Funds.*?(\d{{1,3}}(?:,\d{{3}})*(?:\.\d+)?)", content
)

if not matches:
    print("No deposits found for today.")
    exit()

# --- CONVERT AMOUNTS TO FLOATS ---
deposits = [float(amount.replace(",", "")) for amount in matches]
total_sales = sum(deposits)

# --- CALCULATE COMMISSION ---
commission = total_sales * (commission_rate / 100)
profit = total_sales - commission

# --- ASK HOW MUCH YOU PAID THE WORKER ---
paid = float(input(f"Enter amount already paid to {worker_name}: "))

overpaid = paid - commission
underpaid = -overpaid if overpaid < 0 else 0
overpaid = overpaid if overpaid > 0 else 0

# --- PRINT SUMMARY ---
print("\n--- COMMISSION SUMMARY ---")
print(f"Worker name: {worker_name}")
print(f"Total sales from statement: KES {total_sales:.2f}")
print(f"Commission rate: {commission_rate}%")
print(f"Worker pay: KES {commission:.2f}")
print(f"Profit: KES {profit:.2f}")
print(f"Overpaid: KES {overpaid:.2f}")
print(f"Underpaid: KES {underpaid:.2f}")
print("---------------------------")
