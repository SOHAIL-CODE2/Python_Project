# Integrated Expense, Attendance, Grading and Billing Manager

A console-based Python application built from the Client Practice Set requirements. It uses only the Python standard library.

## Run the program

Open a terminal in this folder and run:

```text
python main.py
```

Records stay in memory while the program is running and are cleared when it exits. The Reports menu can export a selected report to a `.txt` file.

## Features

- A looping main menu that rejects invalid choices and prompts again.
- Expense entry, category totals, grand total, and highest and lowest expenses.
- Attendance entry, percentage calculation, Eligible/Warning/Shortage status, and attendance summary.
- Configurable subject counts, report cards, grade scale, subject-level pass rule, and class summary.
- Itemized bills, subtotal-based discount slabs, tax at 18% after discount, and two-decimal totals.
- Aligned reports, clear messages when there is no data, and optional text-file export.
- Shared input validation and graceful handling of Ctrl+C and end-of-input.

## Files

- `main.py` — application entry point and main menu.
- `identity.py` — prints your name and roll number from every function.
- `validators.py` — reusable input validation helpers.
- `expenses.py` — expense recording and summaries.
- `attendance.py` — attendance calculations and summaries.
- `grading.py` — mark entry, grade assignment, and report cards.
- `billing.py` — invoice and money calculations.
- `reports.py` — combined reports and text export.
- `tests/test_app.py` — standard-library automated checks.
- `test_log.md` — recorded test results.
- `sample_output.txt` — examples of formatted module output.

## Run the checks

```text
python -m unittest discover -s tests -v
```

The checks were run with Python 3.12. The code uses Python 3.8-compatible syntax and standard-library modules only.

## Important rules

- Expense categories are Food, Travel, Utilities, Stationery, and Other. Expense amounts must be positive and may have up to two decimal places.
- Attendance must have at least one working day. Present days must be within `0..total_days`. Status boundaries are 75% for Eligible and 60% for Warning.
- Marks must be from 0 through 100. Grades use the specified percentage bands. Any subject mark below 35 makes the result FAIL, even when the overall grade is higher.
- Billing discounts are based on subtotal: 0% below 1,000; 5% from 1,000; 10% from 5,000; and 15% from 10,000. Tax is calculated after the discount.
- `Decimal` is used for money and percentage calculations to avoid common binary floating-point rounding surprises.

## Design notes

The original specification requests a name of 2–40 alphabetic characters and spaces. Descriptions and item names accept punctuation because they are labels rather than personal names.

The bill date uses the computer's local date. The tax rate is stored in the `TAX_RATE` constant and can be adjusted in `billing.py`.

The main menu prints `Paras Yadav` and roll number `2601940014` once at startup.