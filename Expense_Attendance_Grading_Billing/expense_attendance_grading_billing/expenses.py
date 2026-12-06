"""Expense records and summaries."""


from decimal import Decimal

from validators import get_category, get_decimal, get_nonempty_text

CATEGORIES = ("Food", "Travel", "Utilities", "Stationery", "Other")


def expense_summary(expenses):
    """Calculate category totals and expense extremes."""
    totals = {category: Decimal("0.00") for category in CATEGORIES}
    for expense in expenses:
        totals[expense["category"]] += expense["amount"]
    grand_total = sum((item["amount"] for item in expenses), Decimal("0.00"))
    highest = max(expenses, key=lambda item: item["amount"], default=None)
    lowest = min(expenses, key=lambda item: item["amount"], default=None)
    return totals, grand_total, highest, lowest


def print_expenses(expenses):
    """Display recorded expenses."""
    if not expenses:
        print("No expense records available.")
        return
    print(f"{'Description':<24}{'Category':<15}{'Amount':>12}")
    for item in expenses:
        print(f"{item['description']:<24}{item['category']:<15}{item['amount']:>12.2f}")


def print_expense_summary(expenses):
    """Display category and overall expense totals."""
    if not expenses:
        print("No expense records available.")
        return
    totals, grand_total, highest, lowest = expense_summary(expenses)
    print(f"{'CATEGORY':<18}{'TOTAL':>12}")
    for category, total in totals.items():
        print(f"{category:<18}{total:>12.2f}")
    print(f"{'GRAND TOTAL':<18}{grand_total:>12.2f}")
    print(f"Highest expense: {highest['description']} ({highest['category']}) - {highest['amount']:.2f}")
    print(f"Lowest expense:  {lowest['description']} ({lowest['category']}) - {lowest['amount']:.2f}")


def expense_menu(expenses):
    """Collect and display expense records."""
    while True:
        print("\nExpense management")
        print("1. Add expense\n2. View all expenses\n3. Expense summary\n4. Back")
        choice = input("Enter your choice (1-4): ").strip()
        if choice == "1":
            description = get_nonempty_text("Description: ")
            category = get_category(f"Category ({'/'.join(CATEGORIES)}): ", CATEGORIES)
            amount = get_decimal("Amount: ", min_val=Decimal("0.01"), places=2)
            expenses.append({"description": description, "category": category, "amount": amount})
            print("Expense added successfully!")
        elif choice == "2":
            print_expenses(expenses)
        elif choice == "3":
            print_expense_summary(expenses)
        elif choice == "4":
            return
        else:
            print("Invalid choice. Enter 1-4.")
