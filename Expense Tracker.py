import json
import os
from datetime import datetime

FILE_NAME = "expenses.json"

def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    return []

def save_data(data):
    with open(FILE_NAME, "w") as f:
        json.dump(data, f, indent=2)

def main():
    transactions = load_data()
    while True:
        print("\n--- EXPENSE TRACKER ---")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Summary & History")
        print("4. Exit")
        choice = input("Choose an option: ").strip()

        if choice in ("1", "2"):
            tx_type = "income" if choice == "1" else "expense"
            desc = input("Description: ").strip()
            category = input("Category (e.g., Food, Rent, Salary): ").strip()
            try:
                amount = float(input("Amount (₹): "))
                if amount <= 0:
                    raise ValueError
            except ValueError:
                print("Invalid amount. Please enter a positive number.")
                continue

            transactions.append({
                "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "type": tx_type,
                "category": category,
                "desc": desc,
                "amount": amount
            })
            save_data(transactions)
            print(f"{tx_type.capitalize()} added!")

        elif choice == "3":
            inc = sum(t["amount"] for t in transactions if t["type"] == "income")
            exp = sum(t["amount"] for t in transactions if t["type"] == "expense")
            print(f"\nTotal Income:  +₹{inc:.2f}")
            print(f"Total Expense: -₹{exp:.2f}")
            print(f"Net Balance:    ₹{inc - exp:.2f}\n")
            for t in transactions:
                sign = "+" if t["type"] == "income" else "-"
                print(f"[{t['date']}] {t['category']} - {t['desc']}: {sign}₹{t['amount']:.2f}")

        elif choice == "4":
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()

