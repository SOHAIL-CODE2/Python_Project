"""Student marks, grades, and class reports."""


from decimal import Decimal

from validators import get_decimal, get_int, get_name

DEFAULT_SUBJECTS = ("Maths", "Science", "English", "History", "Computer")


def calculate_grade(percentage):
    """Return the grade and remark for a percentage."""
    if percentage >= Decimal("90"):
        return "A+", "Outstanding"
    if percentage >= Decimal("80"):
        return "A", "Excellent"
    if percentage >= Decimal("70"):
        return "B", "Very Good"
    if percentage >= Decimal("60"):
        return "C", "Good"
    if percentage >= Decimal("50"):
        return "D", "Satisfactory"
    if percentage >= Decimal("35"):
        return "E", "Pass"
    return "F", "Fail"


def build_student_result(name, subjects, marks):
    """Calculate a student result from subject marks."""
    if not subjects or len(subjects) != len(marks):
        raise ValueError("A mark is required for every subject.")
    if any(mark < 0 or mark > 100 for mark in marks):
        raise ValueError("Marks must be between 0 and 100.")
    total = sum(marks, Decimal("0"))
    maximum = Decimal(100 * len(marks))
    average = total / Decimal(len(marks))
    percentage = total / maximum * Decimal("100")
    grade, remark = calculate_grade(percentage)
    passed = all(mark >= 35 for mark in marks)
    return {"name": name, "subjects": list(subjects), "marks": list(marks),
            "total": total, "maximum": maximum, "average": average,
            "percentage": percentage, "grade": grade, "remark": remark,
            "result": "PASS" if passed else "FAIL"}


def print_report_card(student):
    """Display one student report card."""
    print("\nReport card")
    print(f"Student: {student['name']}")
    print(f"{'Subject':<22}{'Marks':>10}")
    for subject, mark in zip(student["subjects"], student["marks"]):
        print(f"{subject:<22}{mark:>10.2f}")
    print(f"Total: {student['total']:.2f}/{student['maximum']:.2f}")
    print(f"Average: {student['average']:.2f}")
    print(f"Percentage: {student['percentage']:.2f}%")
    print(f"Grade: {student['grade']} ({student['remark']})")
    print(f"Result: {student['result']}")


def class_summary(students):
    """Calculate class average, topper, and pass counts."""
    if not students:
        return None
    class_average = sum((row["percentage"] for row in students), Decimal("0")) / Decimal(len(students))
    topper = max(students, key=lambda row: row["percentage"])
    return {"average": class_average, "topper": topper,
            "pass_count": sum(row["result"] == "PASS" for row in students),
            "fail_count": sum(row["result"] == "FAIL" for row in students)}


def print_class_summary(students):
    """Display class-level results."""
    summary = class_summary(students)
    if summary is None:
        print("No student records available.")
        return
    print(f"Students: {len(students)}")
    print(f"Class average: {summary['average']:.2f}%")
    print(f"Topper: {summary['topper']['name']} ({summary['topper']['percentage']:.2f}%)")
    print(f"Pass count: {summary['pass_count']} | Fail count: {summary['fail_count']}")


def add_student(students):
    """Collect subject marks and save a student result."""
    name = get_name("Student name: ")
    count = get_int("Number of subjects (1-20): ", min_val=1, max_val=20)
    subjects = []
    marks = []
    for index in range(count):
        default = DEFAULT_SUBJECTS[index] if index < len(DEFAULT_SUBJECTS) else f"Subject {index + 1}"
        subject = input(f"Subject {index + 1} name [{default}]: ").strip() or default
        subjects.append(subject)
        marks.append(get_decimal(f"{subject} marks (0-100): ", min_val=0, max_val=100, places=2))
    student = build_student_result(name, subjects, marks)
    students.append(student)
    print_report_card(student)


def grading_menu(students):
    """Open grading options."""
    while True:
        print("\nGrading system")
        print("1. Add student marks\n2. View report cards\n3. Class summary\n4. Back")
        choice = input("Enter your choice (1-4): ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            if not students:
                print("No student records available.")
            else:
                for student in students:
                    print_report_card(student)
        elif choice == "3":
            print_class_summary(students)
        elif choice == "4":
            return
        else:
            print("Invalid choice. Enter 1-4.")
