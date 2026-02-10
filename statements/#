import os
import glob
import subprocess
import re
from datetime import date

worker_name = "Girl"
commission_rate = 30
pdf_password = "569734"

# Path to Termux downloads
downloads = os.path.expanduser("~/storage/downloads/")

# Automatically find the latest M-PESA statement
pdf_files = glob.glob(os.path.join(downloads, "MPESA_Statement_*.pdf"))
if not pdf_files:
    print("No PDF statements found in:", downloads)
    exit()

# Sort by newest file
pdf_files.sort(key=os.path.getmtime, reverse=True)
pdf_file = pdf_files[0]  # take the most recent

txt_file = pdf_file.replace(".pdf", ".txt")

# Convert PDF to text
result = subprocess.run([
    "pdftotext",
    "-upw", pdf_password,  # user password
    pdf_file,
    txt_file
], capture_output=True, text=True)

if result.returncode != 0:
    print("Failed to convert PDF:", pdf_file)
    print("Error:", result.stderr)
    exit()

if not os.path.exists(txt_file):
    print("Text file not created:", txt_file)
    exit()

# Read text
with open(txt_file, "r", encoding="utf-8") as f:
    all_text = f.read()

# Extract Paid In amounts
deposits = re.findall(r'Paid In\s+([\d,]+\.\d{2})', all_text)
deposits = [float(amount.replace(",", "")) for amount in deposits]

if not deposits:
    print("No deposits found in statement.")
    exit()

# --- CALCULATE COMMISSION ---
total_sales = sum(deposits)
commission = total_sales * (commission_rate / 100)
profit = total_sales - commission

# Ask how much you already paid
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
print("---------------------------\n")
