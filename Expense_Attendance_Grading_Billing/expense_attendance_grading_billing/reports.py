"""Combined reports and text export."""


from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

from attendance import print_attendance, print_attendance_summary
from billing import print_invoice
from expenses import print_expense_summary, print_expenses
from grading import print_class_summary


def render_report(report_type, data):
    """Build a text report for one module."""
    output = StringIO()
    with redirect_stdout(output):
        if report_type == "expenses":
            print_expenses(data)
            print_expense_summary(data)
        elif report_type == "attendance":
            print_attendance(data)
            print_attendance_summary(data)
        elif report_type == "grading":
            print_class_summary(data)
        elif report_type == "billing":
            if not data:
                print("No bills available.")
            for bill in data:
                print_invoice(bill)
        else:
            raise ValueError("Unknown report type.")
    return output.getvalue()


def reports_menu(expenses, attendance, students, bills):
    """Display or export module reports."""
    reports = {"1": ("expenses", expenses), "2": ("attendance", attendance),
               "3": ("grading", students), "4": ("billing", bills)}
    while True:
        print("\nReports")
        print("1. Expense report\n2. Attendance report\n3. Grading report\n4. Billing report\n5. Export report to .txt\n6. Back")
        choice = input("Enter your choice (1-6): ").strip()
        if choice == "6":
            return
        if choice in reports:
            report_type, data = reports[choice]
            print(render_report(report_type, data))
        elif choice == "5":
            for key, (report_type, data) in reports.items():
                print(f"{key}. {report_type.title()}")
            report_choice = input("Choose report (1-4): ").strip()
            if report_choice not in reports:
                print("Invalid report choice. Enter 1-4.")
                continue
            report_type, data = reports[report_choice]
            filename = input("Text filename [report.txt]: ").strip() or "report.txt"
            path = Path(filename)
            if path.suffix.lower() != ".txt":
                path = path.with_suffix(".txt")
            try:
                path.write_text(render_report(report_type, data), encoding="utf-8")
                print(f"Report exported to {path.resolve()}.")
            except OSError as error:
                print(f"Could not export report: {error}")
        else:
            print("Invalid choice. Enter 1-6.")
