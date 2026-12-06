# 🔐 Secure Employee Account System

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Project](https://img.shields.io/badge/Project-Beginner-green)
![Status](https://img.shields.io/badge/Status-Learning%20Project-orange)

A console-based employee account creation and login authentication system built with Python.
It practices username validation, password strength checks, account creation, and login attempts through a simple terminal interface.

## 📌 Table of Contents
- [Features](#-features)
- [Project Structure](#-project-structure)
- [Python Concepts Used](#-python-concepts-used)
- [How It Works](#-how-it-works)
- [Password Rules](#-password-rules)
- [How to Run](#-how-to-run)
- [Sample Output](#-sample-output)
- [Learning Objectives](#-learning-objectives)
- [Limitations](#-limitations)

## 🚀 Features
- Create multiple employee accounts in one run
- Validate usernames and prevent empty or duplicate usernames
- Check password strength
- Require password confirmation
- Store account credentials in a Python dictionary during program execution
- Authenticate employee login credentials
- Allow up to 5 login attempts
- Show remaining attempts after a failed login
- Display access denied after maximum failed attempts
- Print clear validation messages

## 📁 Project Structure
```text
Secure-Employee-Account-System/
└── AccountOpening_Passwording.py
```

## 🐍 Python Concepts Used
- `input()` and variables
- `if`, `elif`, and `else`
- `for` and `while` loops
- `break` and `continue`
- Strings and `len()`
- `isupper()`, `islower()`, `isdigit()`
- `isalnum()` and `isspace()`
- Lists for validation errors
- Dictionaries for storing account details
- Membership operator: `in`
- Boolean variables

## 🔄 How It Works
1. The user enters how many accounts they want to create.
2. The program asks for a username and checks that it is not empty or already taken.
3. The user creates a password.
4. The program checks password rules and displays validation errors if needed.
5. The user confirms the password.
6. The account is stored in a dictionary.
7. The program asks for login credentials.
8. Correct credentials allow login; incorrect credentials reduce the remaining attempts.
9. After 5 failed attempts, access is denied.

## 🔑 Password Rules
The code checks for:
- At least 8 characters
- At least one uppercase letter
- At least one lowercase letter
- At least one digit
- Special-character validation
- Whitespace validation

> Note: The current code's special-character condition uses `isalnum()` in a way that does not correctly identify special characters. Review this validation before describing it as a fully working special-character check.

## ▶️ How to Run
**Requirements:** Python 3

1. Clone or download this repository.
2. Open the project folder in a terminal or Python IDE.
3. Run:
```bash
python AccountOpening_Passwording.py
```
4. Follow the prompts shown in the console.

## 💻 Sample Output
```text
==== SECURE EMPLOYEE ACCOUNT SYSTEM ====

Enter Number of Account to Create: 1

----- Account1 -----
Enter Username: sohail
Enter Password: Secure123!
Confirm Enter Password: Secure123!

Account Created Successfully!

====== EMPLOYEE LOGIN ======
Enter Username: sohail
Enter Password: Secure123!

Login Successfully!
Welcome To My Account sohail
```

*Sample output is illustrative; actual messages and behavior may vary depending on the entered values and code flow.*

## 🎯 Learning Objectives
This project is designed to help practice:
- Python fundamentals
- Loop and condition logic
- Input validation
- Dictionary-based data handling
- Password rule checking
- Basic authentication flow
- Error handling with lists

## ⚠️ Limitations
- Account data is stored in memory and is lost when the program exits.
- Passwords are stored as plain text in the dictionary.
- This is a beginner learning project, not a production-ready security system.
- The current special-character validation needs correction.

## 👨‍💻 Author
**MD SOHAIL**

---
*Built with Python 🐍 as a practice project.*
