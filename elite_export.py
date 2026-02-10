#!/usr/bin/env python3
"""
elite_export.py

Generates CSV and Excel reports from EliteHustlerTracker JSON data.
Handles sales, expenses, and M-PESA transactions safely.
"""
import json
import os
from datetime import datetime
from openpyxl import Workbook
import csv

# Paths
REPO_DIR = os.path.expanduser("~/EliteHustlerTracker")
DATA_FILE = os.path.join(REPO_DIR, "tracker_data.json")

timestamp = datetime.now().strftime("%Y%m%d_%H%M")
CSV_FILE = os.path.join(REPO_DIR, f"EliteTracker_{timestamp}.csv")
XLSX_FILE = os.path.join(REPO_DIR, f"EliteTracker_{timestamp}.xlsx")

def load_data():
    if not os.path.exists(DATA_FILE):
        print(f"Data file not found: {DATA_FILE}")
        return {}
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print(f"Failed to load JSON: {e}")
        return {}

def safe_get(item, key, default):
    """Helper to safely get value from dict"""
    return item.get(key, default) if isinstance(item, dict) else default

def export_csv(data):
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Type", "Amount", "Note/Sender", "Time/Date"])
        for s in data.get("sales", []):
            writer.writerow(["Sale", safe_get(s, "amount", 0.0), safe_get(s, "note", ""), safe_get(s, "time", "N/A")])
        for e in data.get("expenses", []):
            writer.writerow(["Expense", safe_get(e, "amount", 0.0), safe_get(e, "note", ""), safe_get(e, "time", "N/A")])
        for m in data.get("mpesa", []):
            writer.writerow(["M-PESA", safe_get(m, "amount", 0.0), safe_get(m, "sender", ""), safe_get(m, "date", "N/A")])
    print(f"✅ CSV report saved: {CSV_FILE}")

def export_excel(data):
    wb = Workbook()
    ws = wb.active
    ws.append(["Type", "Amount", "Note/Sender", "Time/Date"])
    for s in data.get("sales", []):
        ws.append(["Sale", safe_get(s, "amount", 0.0), safe_get(s, "note", ""), safe_get(s, "time", "N/A")])
    for e in data.get("expenses", []):
        ws.append(["Expense", safe_get(e, "amount", 0.0), safe_get(e, "note", ""), safe_get(e, "time", "N/A")])
    for m in data.get("mpesa", []):
        ws.append(["M-PESA", safe_get(m, "amount", 0.0), safe_get(m, "sender", ""), safe_get(m, "date", "N/A")])
    wb.save(XLSX_FILE)
    print(f"✅ Excel report saved: {XLSX_FILE}")

def main():
    data = load_data()
    if not data:
        print("No data to export.")
        return
    # Print detected totals for sanity check
    total_sales = sum(safe_get(s, "amount", 0.0) for s in data.get("sales", []))
    total_expenses = sum(safe_get(e, "amount", 0.0) for e in data.get("expenses", []))
    total_mpesa = sum(safe_get(m, "amount", 0.0) for m in data.get("mpesa", []))
    print(f"Detected totals → Sales: {total_sales}, Expenses: {total_expenses}, M-PESA: {total_mpesa}")
    
    export_csv(data)
    export_excel(data)

if __name__ == "__main__":
    main()
