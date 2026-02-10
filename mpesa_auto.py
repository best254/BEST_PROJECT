#!/usr/bin/env python3
import subprocess
import json
import re
import datetime
import os
import hashlib
import sys

# ---------- CONFIG ----------
DATA_PATH = os.path.expanduser('~/EliteHustlerTracker/tracker_data.json')

RE_TRACKERS = [
    re.compile(r'Confirmed\.?\sYou have received(?: an?)?\s(?:Ksh|KES|KES\.|KSh|KES)\s([\d,]+(?:\.\d+)?)\s(?:from)\s+([A-Z0-9 .]+?)(?:\s+on\s+([\d\/\-\:\s]+))?', re.I),
    re.compile(r'You have received\s(?:Ksh|KES)?\s([\d,]+(?:\.\d+)?)\sfrom\s+([A-Z0-9 .]+)', re.I),
    re.compile(r'credited with\sKsh\s([\d,]+(?:\.\d+)?)\sfrom\s+([A-Z0-9 .]+)', re.I),
]

# ---------- FUNCTIONS ----------
def termux_sms_list():
    """Get SMS from Termux"""
    try:
        out = subprocess.check_output(['termux-sms-list'], stderr=subprocess.STDOUT)
        return json.loads(out)
    except subprocess.CalledProcessError as e:
        print("⚠️ Could not read SMS:", e, file=sys.stderr)
        return []
    except json.JSONDecodeError as e:
        print("⚠️ Failed to parse SMS JSON:", e, file=sys.stderr)
        return []

def parse_sms_for_mpesa(sms):
    """Try to parse M-PESA transaction from an SMS"""
    body = sms.get('body', '')
    for rx in RE_TRACKERS:
        m = rx.search(body)
        if m:
            amount = float(m.group(1).replace(',', ''))
            sender = m.group(2).strip().title() if m.group(2) else "Unknown"
            date_str = m.group(3) if len(m.groups()) >= 3 else None

            tx_dt = None
            if date_str:
                for fmt in ("%d/%m/%y %H:%M", "%d/%m/%Y %H:%M", "%Y-%m-%d %H:%M", "%d/%m/%y", "%d/%m/%Y"):
                    try:
                        tx_dt = datetime.datetime.strptime(date_str.strip(), fmt)
                        break
                    except Exception:
                        continue

            if not tx_dt:
                raw_date = sms.get('date') or sms.get('received') or sms.get('timestamp') or sms.get('date_sent')
                if raw_date:
                    try:
                        ts = int(raw_date)/1000.0
                        tx_dt = datetime.datetime.fromtimestamp(ts)
                    except Exception:
                        tx_dt = None

            tx_date_str = tx_dt.strftime("%Y-%m-%d %H:%M") if tx_dt else "N/A"

            return {
                'amount': amount,
                'sender': sender,
                'date': tx_date_str,
                'body': body
            }
    return None

def load_data():
    if os.path.exists(DATA_PATH):
        try:
            with open(DATA_PATH, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception:
            pass
    # default structure
    return {'sales': [], 'expenses': [], 'mpesa': []}

def save_data(data):
    os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)
    with open(DATA_PATH, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def tx_id_for(tx):
    key = f"{tx.get('amount')}-{tx.get('sender')}-{tx.get('date')}-{tx.get('body')}"
    return hashlib.sha1(key.encode('utf-8')).hexdigest()

# ---------- MAIN ----------
def main():
    sms_list = termux_sms_list()
    if not sms_list:
        print("ℹ️ No SMS available or failed to read SMS.")
        return

    data = load_data()
    existing_ids = {tx_id_for(tx) for tx in data.get('mpesa', [])}
    added = []

    for sms in sms_list:
        parsed = parse_sms_for_mpesa(sms)
        if not parsed:
            continue
        tid = tx_id_for(parsed)
        if tid in existing_ids:
            continue
        data.setdefault('mpesa', []).append(parsed)
        existing_ids.add(tid)
        added.append(parsed)

    if added:
        save_data(data)
        for a in added:
            print(f"✅ Added MPESA: {a['amount']} from {a['sender']} at {a['date']}")
    else:
        print("ℹ️ No new M-PESA transactions detected")

if __name__ == "__main__":
    main()
