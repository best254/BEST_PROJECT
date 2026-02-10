#!/usr/bin/env python3
import json
from datetime import datetime
import os

# ---------- CONFIG ----------
DATA_FILE = os.path.expanduser("~/EliteHustlerTracker/data.json")

# Ensure data file exists
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w") as f:
        json.dump({"sales": [], "expenses": [], "mpesa": []}, f, indent=2)

# ---------- FUNCTIONS ----------
def load_data():
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

def add_sale():
    amount = float(input("Sale amount: "))
    desc = input("Description: ")
    date = datetime.now().isoformat()
    data["sales"].append({"amount": amount, "desc": desc, "date": date})
    save_data(data)
    print("✅ Sale added!")

def add_expense():
    amount = float(input("Expense amount: "))
    desc = input("Description: ")
    date = datetime.now().isoformat()
    data["expenses"].append({"amount": amount, "desc": desc, "date": date})
    save_data(data)
    print("✅ Expense added!")

def add_mpesa():
    amount = float(input("M-PESA transaction amount: "))
    sender = input("Sender name/number: ")
    date = datetime.now().isoformat()
    data["mpesa"].append({"amount": amount, "sender": sender, "date": date})
    save_data(data)
    print("✅ M-PESA transaction recorded!")

def view_summary():
    total_sales = sum(item["amount"] for item in data["sales"])
    total_exp = sum(item["amount"] for item in data["expenses"])
    total_mpesa = sum(item["amount"] for item in data["mpesa"])
    profit = total_sales - total_exp

    print("\n📊 SUMMARY")
    print(f"Total Sales   : {total_sales:.2f}")
    print(f"Total Expenses: {total_exp:.2f}")
    print(f"Profit        : {profit:.2f}")
    print(f"Total M-PESA  : {total_mpesa:.2f}\n")

# ---------- MAIN LOOP ----------
data = load_data()

while True:
    print("EliteHustlerTracker 👑")
    print("1. Add sale")
    print("2. Add expense")
    print("3. Add M-PESA transaction")
    print("4. View summary")
    print("5. Exit")
    choice = input("Choose: ")

    if choice == "1":
        add_sale()
    elif choice == "2":
        add_expense()
    elif choice == "3":
        add_mpesa()
    elif choice == "4":
        view_summary()
    elif choice == "5":
        print("Keep hustling G 👑")
        break
    else:
        print("Invalid choice ❌")
