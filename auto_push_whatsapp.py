#!/usr/bin/env python3
import os
import json
import subprocess
import urllib.parse
from datetime import datetime

# ===== Config =====
REPO_PATH = os.path.expanduser("~/EliteHustlerTracker")
WHATSAPP_NUMBER = "254722912595"  # Replace with your WhatsApp number (no +)
TRACKER_FILE = "hustler_tracker.py"
DATA_FILE = "tracker_data.json"

# ===== Change to repo folder =====
os.chdir(REPO_PATH)

# ===== Run the tracker =====
subprocess.run([os.sys.executable, TRACKER_FILE])

# ===== Stage & commit changes =====
subprocess.run(["git", "add", TRACKER_FILE, DATA_FILE])
subprocess.run([
    "git", "commit", "-m",
    f"EliteHustlerTracker auto commit {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
], stderr=subprocess.DEVNULL)

# ===== Push to GitHub =====
subprocess.run(["git", "push", "-u", "origin", "main"])

# ===== Load tracker summary =====
with open(DATA_FILE, "r") as f:
    data = json.load(f)

summary = (
    f"EliteHustlerTracker Summary:\n"
    f"Sales: {data.get('daily_sales', 0)}\n"
    f"Expenses: {data.get('daily_expenses', 0)}\n"
    f"Profit: {data.get('daily_profit', 0)}"
)

# ===== Open WhatsApp in Termux =====
encoded_msg = urllib.parse.quote(summary)
url = f"https://wa.me/{WHATSAPP_NUMBER}?text={encoded_msg}"
subprocess.run(["termux-open-url", url])

print("✅ Tracker committed, pushed, and WhatsApp summary ready!")
