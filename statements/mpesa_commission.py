import json
import subprocess

# Worker info
worker_name = "Girl"
commission_rate = 30  # percent
paid = 0  # change to amount already paid if any

# Fetch last 100 SMS
sms_json = subprocess.check_output(['termux-sms-list', '-l', '100'])
messages = json.loads(sms_json)

# Function to extract KES amount from message
def extract_amount(msg):
    try:
        if "KES" in msg:
            amt_str = msg.split("KES")[-1].split()[0]
            amt_str = amt_str.replace(',', '').replace('.', '')
            return float(amt_str)
    except:
        return 0
    return 0

# Sum all deposits (you can add filters like "Deposit of Funds")
total_sales = 0
for msg in messages:
    body = msg['body']
    if "Deposit of Funds" in body:
        total_sales += extract_amount(body)

# Calculate commission and profit
commission = total_sales * (commission_rate / 100)
profit = total_sales - commission
overpaid = paid - commission

# Print summary
print(f"Worker name: {worker_name}")
print(f"Total sales today (KES): {total_sales}")
print(f"Commission rate (%): {commission_rate}")
print("--- SUMMARY ---")
print(f"Worker pay: {commission}")
print(f"Your profit: {profit}")
print(f"Overpaid: {overpaid if overpaid>0 else 0}")
print(f"Underpaid: {-overpaid if overpaid<0 else 0}")
