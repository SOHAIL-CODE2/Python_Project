"""Expense, attendance, grading, and billing application."""

from attendance import attendance_menu
from billing import billing_menu
from expenses import expense_menu
from grading import grading_menu
from reports import reports_menu
from identity import print_identity


def display_menu():
    """Display the numbered main menu."""
    print("\nExpense, attendance, grading and billing")
    print("1. Expense Management\n2. Attendance Management\n3. Grading System")
    print("4. Billing System\n5. View Reports\n6. Exit")


def main():
    """Run the application menu loop."""
    print_identity()
    expenses = []
    attendance = []
    students = []
    bills = []
    try:
        while True:
            display_menu()
            choice = input("Enter your choice (1-6): ").strip()
            if choice == "1":
                expense_menu(expenses)
            elif choice == "2":
                attendance_menu(attendance)
            elif choice == "3":
                grading_menu(students)
            elif choice == "4":
                billing_menu(bills)
            elif choice == "5":
                reports_menu(expenses, attendance, students, bills)
            elif choice == "6":
                print("Thank you for using the system. Goodbye!")
                return
            else:
                print("Invalid choice. Enter a number between 1 and 6.")
    except (KeyboardInterrupt, EOFError):
        print("\nInput cancelled. Goodbye!")


main()
