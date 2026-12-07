"""
Command-Line Secure Password Generator (Beginner & Terminal Tier)
Track: Python Programming | Task 3
Oasis Infobyte — SIP
Author: Galla Chandana
"""

import sys
import secrets
import string

def generate_cli_password(length, use_upper, use_lower, use_digits, use_symbols):
    pools = []
    guaranteed = []

    if use_upper:
        pools.append(string.ascii_uppercase)
        guaranteed.append(secrets.choice(string.ascii_uppercase))
    if use_lower:
        pools.append(string.ascii_lowercase)
        guaranteed.append(secrets.choice(string.ascii_lowercase))
    if use_digits:
        pools.append(string.digits)
        guaranteed.append(secrets.choice(string.digits))
    if use_symbols:
        symbols = "!@#$%^&*()-_+=<>?"
        pools.append(symbols)
        guaranteed.append(secrets.choice(symbols))

    all_chars = [c for p in pools for c in p]
    remaining = length - len(guaranteed)
    random_part = [secrets.choice(all_chars) for _ in range(remaining)]
    
    full = guaranteed + random_part
    for i in range(len(full) - 1, 0, -1):
        j = secrets.randbelow(i + 1)
        full[i], full[j] = full[j], full[i]

    return "".join(full)

def run():
    print("=" * 65)
    print("  OASIS INFOBYTE SIP — PYTHON TASK 3: SECURE PASSWORD GENERATOR ")
    print("                   Developer: Galla Chandana                   ")
    print("=" * 65)

    while True:
        try:
            raw_len = input("\nEnter desired password length (minimum 8) [or 'q' to quit]: ").strip()
            if raw_len.lower() in ('q', 'quit', 'exit'):
                print("Exiting generator. Stay secure!\n")
                break

            length = int(raw_len)
            if length < 8:
                print("Error: Minimum password length is 8 characters for security.")
                continue

            print("\nSelect character types to include (yes/no):")
            up = input("Include Uppercase letters (A-Z)? [y/n]: ").strip().lower() == 'y'
            lo = input("Include Lowercase letters (a-z)? [y/n]: ").strip().lower() == 'y'
            di = input("Include Numbers (0-9)? [y/n]: ").strip().lower() == 'y'
            sy = input("Include Special symbols (!@#$)? [y/n]: ").strip().lower() == 'y'

            if sum([up, lo, di, sy]) < 2:
                print("Error: You must select at least 2 character types.")
                continue

            pwd = generate_cli_password(length, up, lo, di, sy)

            print("\n" + "-" * 50)
            print(f"Generated Password: {pwd}")
            print(f"Length: {len(pwd)} characters")
            print("-" * 50)

            again = input("\nGenerate another password? [y/n]: ").strip().lower()
            if again != 'y':
                print("Session finished.\n")
                break

        except ValueError:
            print("Invalid input! Please enter a valid whole number for length.")

if __name__ == "__main__":
    run()

