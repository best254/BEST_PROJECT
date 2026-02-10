from data_handler import load_data, save_data

data = load_data()
print("Before adding:", data)

# Add dummy entries
data["sales"].append({"amount": 100, "note": "Test sale"})
data["expenses"].append({"amount": 50, "note": "Test expense"})
data["mpesa"].append({"amount": 150, "sender": "PAUL OKECH", "date": "2026-01-23 18:31"})

save_data(data)

print("After adding:", load_data())
