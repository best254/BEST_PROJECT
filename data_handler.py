import json
import os

DATA_FILE = "tracker_data.json"

def load_data():
    if not os.path.exists(DATA_FILE):
        return {"sales": [], "expenses": [], "mpesa": []}

    with open(DATA_FILE, "r") as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError:
            data = {}

    # Ensure all keys exist
    for key in ("sales", "expenses", "mpesa"):
        if key not in data:
            data[key] = []

    return data

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)
