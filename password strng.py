import string
from pathlib import Path

from colorama import Fore, init

init(autoreset=True)


def load_common_passwords(file_path):
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            return {line.strip() for line in f if line.strip()}
    except FileNotFoundError:
        print(Fore.RED + "[!] password dataset file not found!")
        return None


common_passwords = load_common_passwords(
    Path(__file__).with_name("xato-net-10-million-passwords-100.txt")
)
if common_passwords is None:
    raise SystemExit(1)

password = input(Fore.CYAN + "Enter your password:")
print("\n" + Fore.YELLOW + "Password Strength Analysis:\n")
print("-" * 30)

if password in common_passwords:
    print(Fore.RED + "[!] This password is in common_pass_words:")
    print(Fore.RED + "[!] This password exists in a common password dataset!")
    print(Fore.RED + "Estimated Time to Crack: Instantly!")
    raise SystemExit()

score = 0
charset_size = 0
lowercase = string.ascii_lowercase
uppercase = string.ascii_uppercase
digits = string.digits
symbols = string.punctuation

if len(password) >= 8:
    score += 1
    print(Fore.GREEN + "[+] Good password length")
if len(password) >= 12:
    score += 1
    print(Fore.GREEN + "[+] Excellent password length")
if any(char in lowercase for char in password):
    score += 1
    charset_size += len(lowercase)
    print(Fore.GREEN + "[+] Contains lowercase letters")
if any(char in uppercase for char in password):
    score += 1
    charset_size += len(uppercase)
    print(Fore.GREEN + "[+] Contains uppercase letters")
if any(char in digits for char in password):
    score += 1
    charset_size += len(digits)
    print(Fore.GREEN + "[+] Contains digits")
if any(char in symbols for char in password):
    score += 1
    charset_size += len(symbols)
    print(Fore.GREEN + "[+] Contains symbols")

if charset_size == 0:
    charset_size = 26

#calculate combinations
combinations = charset_size ** len(password)

#assume attacker guesses per second
guesses_per_second = 1000000000  # 1 billion guesses per second

second=combinations/guesses_per_second
def convert_time(seconds):
    minutes=seconds/60
    hours=minutes/60
    days=hours/24
    years=days/365

    if seconds<60:
        return f"{seconds:.2f} seconds"
    elif minutes<60:
        return f"{minutes:.2f} minutes" 
    elif hours<24:
        return f"{hours:.2f} hours"
    elif days<365:
        return f"{days:.2f} days"
    else:
        return f"{years:.2f} years"

print("\n"+ Fore.YELLOW +"Strength Result")
print("-"*30)

if score<=1:
    print(Fore.RED + "Weak password")
elif score==2:
    print(Fore.YELLOW + "Moderate password")
elif score==3:
    print(Fore.BLUE + "Strong password")
else:
    print(Fore.GREEN + "Very Strong password")

print(Fore.MAGENTA + f"Estimated Time to Crack: {convert_time(second)}")