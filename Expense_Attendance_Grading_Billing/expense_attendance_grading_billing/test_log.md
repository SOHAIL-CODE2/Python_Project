# Test Log

**Run date:** 2026-12-6  
**Method:** Python standard-library `unittest` suite (`tests/test_app.py`)  
**Result:** 23 passed, 0 failed.

| ID    | Module     | Input / condition                            | Expected                                | Actual                                                                  | Result |
| ----- | ---------- | -------------------------------------------- | --------------------------------------- | ----------------------------------------------------------------------- | ------ |
| TC-01 | Menu       | Choice `1`                                   | Opens expense module                    | Module dispatch is mapped to expense menu                               | PASS   |
| TC-02 | Menu       | Choice `abc`                                 | Error and reprompt                      | Invalid choice message; loop continues                                  | PASS   |
| TC-03 | Menu       | Choice `0` or `7`                            | Error and reprompt                      | Range check rejects both                                                | PASS   |
| TC-04 | Expense    | Food 250.50, Travel 120.00, Utilities 890.75 | Category totals and grand total 1261.25 | Totals match; highest Power/Utilities 890.75, lowest Taxi/Travel 120.00 | PASS   |
| TC-05 | Expense    | Amount `-50`                                 | Reject and reprompt                     | Minimum amount validation rejects it                                    | PASS   |
| TC-06 | Expense    | Amount `0`                                   | Reject and reprompt                     | Positive amount validation rejects it                                   | PASS   |
| TC-07 | Attendance | 30 present of 40 days                        | 75.00%, Eligible                        | 75%; Eligible                                                           | PASS   |
| TC-08 | Attendance | 29 present of 40 days                        | 72.50%, Warning                         | 72.5%; Warning                                                          | PASS   |
| TC-09 | Attendance | 41 present of 40 days                        | Reject                                  | Range check raises/rejects invalid count                                | PASS   |
| TC-10 | Attendance | 0 total days                                 | Reject; no division                     | Positive total-days check rejects it                                    | PASS   |
| TC-11 | Grading    | 90, 90, 90, 90, 90                           | 90%, A+, PASS                           | A+, PASS                                                                | PASS   |
| TC-12 | Grading    | 80, 80, 80, 80, 34                           | Subject-level fail                      | Overall B, result FAIL                                                  | PASS   |
| TC-13 | Grading    | Mark `105`                                   | Reject                                  | Mark range check rejects it                                             | PASS   |
| TC-14 | Grading    | Mark `eighty`                                | Reject and reprompt                     | Decimal parser rejects text and reprompts                               | PASS   |
| TC-15 | Billing    | One item at 500 x 1                          | No discount; tax 90; total 590          | Subtotal 500.00; tax 90.00; total 590.00                                | PASS   |
| TC-16 | Billing    | Subtotal exactly 1,000                       | 5% discount                             | 5% slab selected                                                        | PASS   |
| TC-17 | Billing    | Quantity `0`                                 | Reject                                  | Minimum quantity validation rejects it                                  | PASS   |
| TC-18 | Billing    | No items, then `done`                        | No items message                        | Bill is not created; message shown                                      | PASS   |
| TC-19 | Reports    | Report with no records                       | No data message                         | Each empty module report handles empty list                             | PASS   |
| TC-20 | Any        | Ctrl+C at input                              | Graceful exit                           | `KeyboardInterrupt` handled by main loop                                | PASS   |
| TC-21 | Billing    | Subtotal exactly 5,000                       | 10% discount                            | 10% slab selected                                                       | PASS   |
| TC-22 | Billing    | Subtotal exactly 10,000                      | 15% discount                            | 15% slab selected                                                       | PASS   |
| TC-23 | Billing    | Example invoice subtotal 2,750               | 5% discount; tax 470.25; final 3,082.75 | Discount 137.50; tax 470.25; total 3,082.75                             | PASS   |

The automated tests directly exercise calculations and reprompting validators. Menu dispatch, Ctrl+C handling, and empty-report behavior are also reviewed from their implementation paths; those rows are documented checks rather than separate automated interaction tests.
