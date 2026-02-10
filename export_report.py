#!/usr/bin/env python3
from data_handler import load_data
from datetime import datetime
import csv
import os
from openpyxl import Workbook

REPO_DIR = os.path.expanduser("~/EliteHustlerTracker")
CSV_FILE = os.path.join(REPO_DIR, f"EliteTracker_{datetime.now().strftime('%Y%m%d_%H%M')}.csv")
XLSX_FILE = os.path.join(REPO_DIR, f"EliteTracker_{datetime.now().strftime('%Y%m%d_%H%M')}.xlsx")

def export_csv(data):
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Type", "Amount", "Note/Sender", "Date"])
        for s in data["sales"]:
            writer.writerow(["Sale", s["amount"], s.get("note",""), s["time"]])
        for e in data["expenses"]:
            writer.writerow(["Expense", e["amount"], e.get("note",""), e["time"]])
        for m in data["mpesa"]:
            writer.writerow(["M-PESA", m["amount"], m.get("sender",""), m["date"]])
    print(f"✅ CSV report saved: {CSV_FILE}")

def export_excel(data):
    wb = Workbook()
    ws = wb.active
    ws.title = "EliteHustlerTracker"
    ws.append(["Type", "Amount", "Note/Sender", "Date"])
    for s in data["sales"]:
        ws.append(["Sale", s["amount"], s.get("note",""), s["time"]])
    for e in data["expenses"]:
        ws.append(["Expense", e["amount"], e.get("note",""), e["time"]])
    for m in data["mpesa"]:
        ws.append(["M-PESA", m["amount"], m.get("sender",""), m["date"]])
    wb.save(XLSX_FILE)
    print(f"✅ Excel report saved: {XLSX_FILE}")

def main():
    data = load_data()
    export_csv(data)
    export_excel(data)

if __name__ == "__main__":
    main()
