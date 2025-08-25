import json, os, datetime

DATA_FILE = os.path.join(os.path.dirname(__file__), "data", "records.json")

def _load_data():
    if not os.path.exists(DATA_FILE):
        return {"income": [], "expense": []}
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def _save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

def add_expense(amount, category="General"):
    data = _load_data()
    entry = {
        "amount": amount,
        "category": category,
        "date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    data["expense"].append(entry)
    _save_data(data)
    print(f"❌ Expense of {amount} added under {category}")

def get_total_expense():
    data = _load_data()
    return sum(item["amount"] for item in data["expense"])
