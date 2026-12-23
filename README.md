# Password Strength Checker

A Python command-line tool that checks password strength and whether a password appears in a dataset of commonly used passwords.

## Features

- Detects commonly used passwords
- Checks password length
- Checks for lowercase letters, uppercase letters, digits, and symbols
- Estimates the time required to crack the password
- Uses color-coded terminal output

## Requirements

- Python 3
- `colorama`

## Setup

From the project directory:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install colorama
```

## Usage

Run:

```powershell
python "password strng.py"
```

Enter a password when prompted. The script compares it against `xato-net-10-million-passwords-100.txt` and displays a strength analysis.
