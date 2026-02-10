#!/usr/bin/env python3

import json
import os
import subprocess
import time
import schedule

# === Paths ===
DATA_DIR = os.path.expanduser('~/SuperApp/test_data')
MPESA_FILE = os.path.join(DATA_DIR, 'mpesa_test.json')

# === Helper Functions ===
def load_test_mpesa(path=MPESA_FILE):
    if not os.path.exists(path):
        return []
    with open(path, 'r') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def notify(text):
    subprocess.run(["termux-toast", text])
    subprocess.run(["termux-vibrate", "-d", "500"])

def setup_reminders():
    schedule.every().day.at("09:00").do(notify, "⏰ Check your budget and sales today!")
    schedule.every().day.at("12:00").do(notify, "🍽️ Eat according to your budget!")
    schedule.every().day.at("14:00").do(notify, "💵 Pay your workers today!")

# === App Data ===
sales = []

# === App Functions ===
def add_sale():
    customer = input("Customer name: ").strip()
    if not customer:
        print("⚠️ Customer name cannot be empty!")
        return
    try:
        amount = float(input("Amount: ").strip())
    except ValueError:
        print("⚠️ Invalid amount entered!")
        return
    product = input("Product (or Unknown): ").strip() or "Unknown"

    # Load existing sales safely
    try:
        with open('test_data/mpesa_test.json', 'r') as f:
            sales = json.load(f)
    except:
        sales = []

    # Append new sale
    from datetime import datetime
    sale = {
        "body": f"Confirmed. You have received Ksh{amount} from {customer} today",
        "date": str(datetime.now()),
        "product": product
    }
    sales.append(sale)

    # Save back
    with open('test_data/mpesa_test.json', 'w') as f:
        json.dump(sales, f, indent=4)

    print(f"✅ Sale for {customer} of Ksh{amount} recorded!")
def list_sales():
    print("All sales:")
    for s in sales:
        print(f"{s['customer']} - Ksh {s['amount']}")

def analytics():
    total = sum(s['amount'] for s in sales)
    print(f"Total sales: Ksh {total}")
    notify(f"Total sales so far: Ksh {total}")

def add_worker():
    name = input("Worker name: ")
    print(f"Worker {name} added.")
    notify(f"Worker {name} added.")

def pay_workers():
    amount = float(input("Amount to pay each worker: "))
    print(f"Paid {amount} to each worker.")
    notify(f"Workers paid Ksh {amount} each.")

def suggest_budget():
    total = sum(s['amount'] for s in sales)
    savings = total * 0.3
    reinvest = total * 0.5
    spend = total * 0.2
    print(f"Budget Suggestion: Save Ksh {savings}, Reinvest Ksh {reinvest}, Spend Ksh {spend}")
    notify(f"Budget suggested. Save {savings}, Reinvest {reinvest}, Spend {spend}")

def food_reminder():
    print("🍞 Eat simple: bread, ugali, tea.")
    notify("🍽️ Eat simple: bread, ugali, tea.")

# === Main Menu ===
def main():
    setup_reminders()
    while True:
        print("\n=== Super App Daily Manager ===")
        print("1. Add Sale")
        print("2. List Sales")
        print("3. Analytics")
        print("4. Add Worker")
        print("5. Pay Workers")
        print("6. Suggest Budget")
        print("7. Food Reminder")
        print("8. Exit")
        choice = input("Choose: ")

        if choice == "1":
            add_sale()
        elif choice == "2":
            list_sales()
        elif choice == "3":
            analytics()
        elif choice == "4":
            add_worker()
        elif choice == "5":
            pay_workers()
        elif choice == "6":
            suggest_budget()
        elif choice == "7":
            food_reminder()
        elif choice == "8":
            print("👋 Goodbye!")
            break
        else:
            print("Invalid choice!")

        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()
