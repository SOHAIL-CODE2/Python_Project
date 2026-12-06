"""Attendance calculations and reports."""


from decimal import Decimal

from validators import get_int, get_name, get_nonempty_text


def attendance_percentage(present, total_days):
    """Calculate attendance percentage and validate day counts."""
    if total_days <= 0:
        raise ValueError("Total working days must be positive.")
    if not 0 <= present <= total_days:
        raise ValueError("Days present must be between 0 and total working days.")
    return Decimal(present) / Decimal(total_days) * Decimal("100")


def attendance_status(percentage):
    """Return the attendance status for a percentage."""
    if percentage >= Decimal("75"):
        return "Eligible"
    if percentage >= Decimal("60"):
        return "Warning"
    return "Shortage"


def attendance_summary(records):
    """Summarize average, high, low, and status counts."""
    if not records:
        return None
    percentages = [attendance_percentage(row["present"], row["total_days"]) for row in records]
    counts = {"Eligible": 0, "Warning": 0, "Shortage": 0}
    for pct in percentages:
        counts[attendance_status(pct)] += 1
    highest_index = max(range(len(records)), key=lambda i: percentages[i])
    lowest_index = min(range(len(records)), key=lambda i: percentages[i])
    return {
        "average": sum(percentages, Decimal("0")) / Decimal(len(percentages)),
        "highest": (records[highest_index], percentages[highest_index]),
        "lowest": (records[lowest_index], percentages[lowest_index]),
        "counts": counts,
    }


def print_attendance(records):
    """Display attendance records in columns."""
    if not records:
        print("No attendance records available.")
        return
    print(f"{'Name':<20}{'ID':<16}{'Total':>8}{'Present':>10}{'Percent':>12}  Status")
    for row in records:
        pct = attendance_percentage(row["present"], row["total_days"])
        print(f"{row['name']:<20}{row['id']:<16}{row['total_days']:>8}{row['present']:>10}{pct:>11.2f}%  {attendance_status(pct)}")


def print_attendance_summary(records):
    """Display attendance summary statistics."""
    summary = attendance_summary(records)
    if summary is None:
        print("No attendance records available.")
        return
    high, high_pct = summary["highest"]
    low, low_pct = summary["lowest"]
    print(f"Total people: {len(records)}")
    print(f"Average attendance: {summary['average']:.2f}%")
    print(f"Highest: {high['name']} ({high_pct:.2f}%)")
    print(f"Lowest: {low['name']} ({low_pct:.2f}%)")
    print(" | ".join(f"{label}: {count}" for label, count in summary["counts"].items()))


def attendance_menu(records):
    """Collect attendance records from the user."""
    total_days = None
    while True:
        print("\nAttendance management")
        print("1. Set working days\n2. Add person\n3. View attendance\n4. Attendance summary\n5. Back")
        choice = input("Enter your choice (1-5): ").strip()
        if choice == "1":
            total_days = get_int("Total working days (at least 1): ", min_val=1)
            print(f"Working days set to {total_days}.")
        elif choice == "2":
            if total_days is None:
                total_days = get_int("Total working days (at least 1): ", min_val=1)
            name = get_name("Name: ")
            person_id = get_nonempty_text("ID: ", max_length=30)
            present = get_int(f"Days present (0-{total_days}): ", min_val=0, max_val=total_days)
            records.append({"name": name, "id": person_id, "total_days": total_days, "present": present})
            print("Attendance recorded successfully!")
        elif choice == "3":
            print_attendance(records)
        elif choice == "4":
            print_attendance_summary(records)
        elif choice == "5":
            return
        else:
            print("Invalid choice. Enter 1-5.")
