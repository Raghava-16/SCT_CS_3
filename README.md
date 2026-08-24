# SCT_CS_3
# Secure Password Strength Assessor

A Python-based command-line utility designed to evaluate the strength of user passwords based on standard cybersecurity credential policies. This project was developed to demonstrate fundamental security concepts, including secure command-line input handling and regular expression (regex) pattern matching.

## 🚀 Features
* **Comprehensive Complexity Checks:** Evaluates passwords for length (8+ and 12+ characters), uppercase letters, lowercase letters, numerical digits, and special symbols.
* **Secure Input Handling:** Utilizes Python's `getpass` module to securely mask user input in the terminal, preventing plaintext passwords from being logged in `bash` or `zsh` history.
* **Regex Integration:** Uses the `re` module for fast, precise character detection.
* **Actionable Feedback:** Generates a detailed vulnerability report and provides specific suggestions for users to improve weak passwords.
* **Graded Assessment:** Outputs a clear strength rating ranging from "WEAK" to "VERY STRONG".

## 🛠️ Prerequisites
This script uses only built-in Python libraries. No external dependencies or `pip` installations are required.
* Python 3.x

## 💻 Usage
Run the script interactively from your terminal. 

```bash
python password_strength.py
