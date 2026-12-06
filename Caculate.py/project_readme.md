# 🧮 Python CLI Calculator

A simple, beginner-friendly Command-Line Interface (CLI) calculator built using Python. It performs basic arithmetic as well as advanced mathematical operations directly in your terminal.

## ✨ Features

The calculator supports 8 different mathematical operations:
1. **Addition (`+`)** – Adds two numbers.
2. **Subtraction (`-`)** – Subtracts the second number from the first.
3. **Multiplication (`*`)** – Multiplies two numbers.
4. **Division (`/`)** – Divides the first number by the second (includes zero-division protection).
5. **Floor Division (`//`)** – Returns the largest integer less than or equal to the division result.
6. **Modulus (`%`)** – Finds the remainder of a division (includes checks for zero and divisor size).
7. **Power (`**`)** – Raises the first number to the power of the second.
8. **Square ($x^2$)** – Calculates the square of a single number.

## 📋 Prerequisites

* **Python 3.x** installed on your system.

## 🚀 How to Run

1. Download or clone the repository to your local machine.
2. Open your terminal or command prompt and navigate to the project directory.
3. Run the script using the following command:

```bash
python Calculate.py
```

## 💻 Usage Example

Once you run the script, you will see a menu of operations. Enter the number corresponding to your desired operation and follow the on-screen prompts:

```text
==== CALCULATE ====
1.   Addition
2.   Subtraction
3.   Multiple
4.   Division
5.   Floor division
6.   Modulas
7.   Power
8.   Square
Enter the Choise Number:- 1
Enter The First Value:- 15
Enter The Second Value:- 25
Result: 40.0
```

## 🛡️ Error Handling

* **Division by Zero:** Prevents crashes when attempting to divide, floor-divide, or find the modulus with `0` as the second value.
* **Invalid Choice:** Alerts the user if a menu number outside the `1–8` range is entered.

## 🤝 Contributing

Feel free to fork this project, suggest improvements (such as adding a continuous loop or trigonometric functions), and submit a pull request!