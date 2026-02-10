import json
import os
from datetime import datetime, timedelta

DATA_FILE = "tracker_data.json"

if os.path.exists(DATA_FILE):
    with open(DATA_FILE, "r") as f:
        data = json.load(f)
else:
    data = {"sales": [], "expenses": []}

def save_data():
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)
    print("✅ Data saved!\n")

def add_sale():
    try:
        amount = float(input("Sale amount: "))
        data["sales"].append({"amount": amount, "time": datetime.now().isoformat()})
        print("Sale added ✅")
        save_data()
    except:
        print("❌ Invalid amount")

def add_expense():
    try:
        amount = float(input("Expense amount: "))
        data["expenses"].append({"amount": amount, "time": datetime.now().isoformat()})
        print("Expense added ✅")
        save_data()
    except:
        print("❌ Invalid amount")

def calculate(days):
    now = datetime.now()
    sales = [s for s in data["sales"] if datetime.fromisoformat(s["time"]) >= now - timedelta(days=days)]
    expenses = [e for e in data["expenses"] if datetime.fromisoformat(e["time"]) >= now - timedelta(days=days)]
    return sum(s["amount"] for s in sales), sum(e["amount"] for e in expenses)

def summary():
    d_sales, d_exp = calculate(1)
    w_sales, w_exp = calculate(7)

    print("\n📊 DAILY")
    print("Sales:", d_sales)
    print("Expenses:", d_exp)
    print("Profit:", d_sales - d_exp)

    print("\n📊 WEEKLY")
    print("Sales:", w_sales)
    print("Expenses:", w_exp)
    print("Profit:", w_sales - w_exp)
    print()

def main():
    while True:
        print("EliteHustlerTracker 👑")
        print("1. Add sale")
        print("2. Add expense")
        print("3. View summary")
        print("4. Exit")
        c = input("Choose: ")

        if c == "1":
            add_sale()
        elif c == "2":
            add_expense()
        elif c == "3":
            summary()
        elif c == "4":
            print("Keep hustling G 👑")
            break
        else:
            print("Invalid choice ❌")

if __name__ == "__main__":
    main()
