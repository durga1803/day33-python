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

def add_income(amount, source="Other"):
    data = _load_data()
    entry = {
        "amount": amount,
        "source": source,
        "date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    data["income"].append(entry)
    _save_data(data)
    print(f"✅ Income of {amount} added from {source}")

def get_total_income():
    data = _load_data()
    return sum(item["amount"] for item in data["income"])
