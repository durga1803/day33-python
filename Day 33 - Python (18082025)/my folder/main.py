from finance.income import add_income
from finance.expense import add_expense
from finance.summary import print_summary

def cli():
    print("💰 Finance Tracker CLI")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. Show Summary")
    print("4. Exit")

    while True:
        choice = input("\nEnter choice: ")
        
        if choice == "1":
            amount = float(input("Enter income amount: "))
            source = input("Enter income source: ")
            add_income(amount, source)
        elif choice == "2":
            amount = float(input("Enter expense amount: "))
            category = input("Enter expense category: ")
            add_expense(amount, category)
        elif choice == "3":
            print_summary()
        elif choice == "4":
            print("👋 Exiting...")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    cli()
