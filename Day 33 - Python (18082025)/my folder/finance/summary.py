from .income import get_total_income
from .expense import get_total_expense

def get_summary():
    total_income = get_total_income()
    total_expense = get_total_expense()
    savings = total_income - total_expense
    
    return {
        "Total Income": total_income,
        "Total Expense": total_expense,
        "Savings": savings
    }

def print_summary():
    summary = get_summary()
    print("\n📊 Finance Summary:")
    for key, value in summary.items():
        print(f"{key}: {value}")
