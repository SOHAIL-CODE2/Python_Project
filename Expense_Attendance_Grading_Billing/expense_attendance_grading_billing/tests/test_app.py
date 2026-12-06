"""Automated checks for application calculations and input validation."""


import sys
import unittest
from decimal import Decimal
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from attendance import attendance_percentage, attendance_status, attendance_summary
from billing import calculate_discount, calculate_invoice
from expenses import expense_summary
from grading import build_student_result, calculate_grade, class_summary
from validators import get_decimal, get_int, get_name


class PracticeSetTests(unittest.TestCase):
    def setUp(self):
        """Suppress application prints during each test."""
        self.quiet_print = patch("builtins.print")
        self.quiet_print.start()
        self.addCleanup(self.quiet_print.stop)

    def test_expense_category_and_grand_totals(self):
        """Check expense category totals and extremes."""
        rows = [{"description": "Lunch", "category": "Food", "amount": Decimal("250.50")},
                {"description": "Taxi", "category": "Travel", "amount": Decimal("120.00")},
                {"description": "Power", "category": "Utilities", "amount": Decimal("890.75")}]
        totals, grand, high, low = expense_summary(rows)
        self.assertEqual(totals["Food"], Decimal("250.50"))
        self.assertEqual(grand, Decimal("1261.25"))
        self.assertEqual(high["description"], "Power")
        self.assertEqual(low["description"], "Taxi")

    def test_attendance_percentage(self):
        """Check attendance percentage calculation."""
        self.assertEqual(attendance_percentage(30, 40), Decimal("75"))

    def test_attendance_eligible_boundary(self):
        """Check the eligible attendance boundary."""
        self.assertEqual(attendance_status(Decimal("75")), "Eligible")

    def test_attendance_warning_boundary(self):
        """Check the warning attendance boundary."""
        self.assertEqual(attendance_status(Decimal("60")), "Warning")

    def test_attendance_shortage_below_60(self):
        """Check the shortage attendance status."""
        self.assertEqual(attendance_status(Decimal("59.99")), "Shortage")

    def test_attendance_summary(self):
        """Check attendance aggregate statistics."""
        rows = [{"name": "Asha Rao", "id": "1", "total_days": 40, "present": 38},
                {"name": "Ravi Kumar", "id": "2", "total_days": 40, "present": 27},
                {"name": "Meena Das", "id": "3", "total_days": 40, "present": 20}]
        summary = attendance_summary(rows)
        self.assertEqual(summary["average"].quantize(Decimal("0.01")), Decimal("70.83"))
        self.assertEqual(summary["counts"], {"Eligible": 1, "Warning": 1, "Shortage": 1})

    def test_zero_total_days_rejected(self):
        """Check that zero working days are rejected."""
        with self.assertRaises(ValueError):
            attendance_percentage(0, 0)

    def test_present_above_total_rejected(self):
        """Check that present days cannot exceed total days."""
        with self.assertRaises(ValueError):
            attendance_percentage(41, 40)

    def test_grade_a_plus_boundary(self):
        """Check the A+ grade boundary."""
        self.assertEqual(calculate_grade(Decimal("90"))[0], "A+")

    def test_grade_a_boundary(self):
        """Check the A grade boundary."""
        self.assertEqual(calculate_grade(Decimal("80"))[0], "A")

    def test_grade_b_boundary(self):
        """Check the B grade boundary."""
        self.assertEqual(calculate_grade(Decimal("70"))[0], "B")

    def test_grade_f_boundary(self):
        """Check the F grade boundary."""
        self.assertEqual(calculate_grade(Decimal("34.99"))[0], "F")

    def test_subject_below_35_fails_despite_average(self):
        """Check subject-level failure rule."""
        result = build_student_result("Asha Rao", ["A", "B", "C", "D", "E"],
                                      [Decimal(80), Decimal(80), Decimal(80), Decimal(80), Decimal(34)])
        self.assertEqual(result["grade"], "B")
        self.assertEqual(result["result"], "FAIL")

    def test_marks_above_100_rejected(self):
        """Check marks above 100 are rejected."""
        with self.assertRaises(ValueError):
            build_student_result("Asha Rao", ["Math"], [Decimal(101)])

    def test_class_summary(self):
        """Check class average, topper, and pass count."""
        rows = [build_student_result("Asha Rao", ["Math"], [Decimal(95)]),
                build_student_result("Ravi Kumar", ["Math"], [Decimal(60)])]
        summary = class_summary(rows)
        self.assertEqual(summary["topper"]["name"], "Asha Rao")
        self.assertEqual(summary["pass_count"], 2)

    def test_discount_below_1000(self):
        """Check the no-discount slab."""
        self.assertEqual(calculate_discount(Decimal("999.99")), Decimal("0.00"))

    def test_discount_at_1000(self):
        """Check the five percent discount boundary."""
        self.assertEqual(calculate_discount(Decimal("1000")), Decimal("0.05"))

    def test_discount_at_5000(self):
        """Check the ten percent discount boundary."""
        self.assertEqual(calculate_discount(Decimal("5000")), Decimal("0.10"))

    def test_discount_at_10000(self):
        """Check the fifteen percent discount boundary."""
        self.assertEqual(calculate_discount(Decimal("10000")), Decimal("0.15"))

    def test_invoice_example(self):
        """Check the worked invoice calculation."""
        items = [{"name": "Notebook", "price": Decimal("45"), "quantity": 10},
                 {"name": "Backpack", "price": Decimal("850"), "quantity": 2},
                 {"name": "Pen Box", "price": Decimal("120"), "quantity": 5}]
        result = calculate_invoice(items)
        self.assertEqual(result["subtotal"], Decimal("2750"))
        self.assertEqual(result["discount_amount"], Decimal("137.50"))
        self.assertEqual(result["tax_amount"], Decimal("470.25"))
        self.assertEqual(result["grand_total"], Decimal("3082.75"))

    def test_invalid_integer_reprompts(self):
        """Check invalid integer input is retried."""
        with patch("builtins.input", side_effect=["abc", "0", "3"]), patch("builtins.print"):
            self.assertEqual(get_int("n: ", min_val=1, max_val=5), 3)

    def test_invalid_amount_reprompts(self):
        """Check invalid amount input is retried."""
        with patch("builtins.input", side_effect=["ten", "-2", "12.50"]), patch("builtins.print"):
            self.assertEqual(get_decimal("amount: ", min_val=Decimal("0.01")), Decimal("12.50"))

    def test_invalid_name_reprompts(self):
        """Check invalid name input is retried."""
        with patch("builtins.input", side_effect=["A", "1234", "Asha Rao"]), patch("builtins.print"):
            self.assertEqual(get_name("name: "), "Asha Rao")


if __name__ == "__main__":
    unittest.main()
