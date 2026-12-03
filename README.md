# PassGuard: Password Strength Checker

## About the Project
PassGuard is a beginner-friendly Python cybersecurity project that checks password strength based on basic security rules.

It evaluates password length and character variety, then provides suggestions to improve password strength.

## Features
- Checks whether the password has at least 12 characters.
- Checks for lowercase letters.
- Checks for uppercase letters.
- Checks for numbers.
- Checks for special symbols.
- Displays a strength rating: Weak, Medium, or Strong.
- Provides suggestions to improve weak passwords.
- Uses Python's `getpass` module to hide password input while typing.

## Technologies Used
- Python 3
- getpass module

## How to Run

1. Install Python 3.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

```bash
python passguard.py
```

5. Enter a sample password to check its strength.

## Example Test Cases

| Sample Password | Result |
|---|---|
| abc123 | Weak |
| Abcdef123! | Medium |
| Abcdefghijk1! | Strong |

## Legal and Ethical Note

This project runs locally and is intended for educational purposes only. Always perform security testing only on systems and accounts that you own or have explicit permission to test.

Never use real or personal passwords for demonstrations or testing.

## Project Purpose
The purpose of PassGuard is to understand basic password security concepts and learn how Python can be used to evaluate password strength.
