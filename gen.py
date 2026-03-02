import argparse
import string
import random
import pyperclip

def generate_password(length=12, use_numbers=True, use_symbols=True):
    # 1. Define the character pool
    letters = string.ascii_letters
    
    # Start with letters, add others if flags are True
    pool = letters
    if use_numbers:
        pool += string.digits
    if use_symbols:
        pool += string.punctuation

    # 2. Generate the password
    # We use random.choices (Python 3.6+) for efficiency
    password_chars = random.choices(pool, k=length)
    password = "".join(password_chars)
    
    return password

def check_strength(password):
    """A simple scoring algorithm for password strength."""
    score = 0
    length = len(password)
    
    # Length Score
    if length >= 8: score += 1
    if length >= 12: score += 1
    if length >= 16: score += 1
    
    # Complexity Score
    if any(c.islower() for c in password): score += 1
    if any(c.isupper() for c in password): score += 1
    if any(c.isdigit() for c in password): score += 1
    if any(c in string.punctuation for c in password): score += 1
    
    # Map score to label
    if score <= 3:
        return "Weak 🔴"
    elif score <= 5:
        return "Medium 🟡"
    else:
        return "Strong 🟢"

def main():
    parser = argparse.ArgumentParser(description="Generate a secure random password")
    
    # Flags
    parser.add_argument("-l", "--length", type=int, default=12, help="Length of the password")
    parser.add_argument("-n", "--no-numbers", action="store_true", help="Exclude numbers")
    parser.add_argument("-s", "--no-symbols", action="store_true", help="Exclude symbols")
    parser.add_argument("-c", "--copy", action="store_true", help="Copy to clipboard automatically")
    
    args = parser.parse_args()

    # Generate
    pwd = generate_password(
        length=args.length, 
        use_numbers=not args.no_numbers, # Logic flips: flag means "exclude"
        use_symbols=not args.no_symbols
    )
    
    strength = check_strength(pwd)

    print(f"\nGenerated Password: {pwd}")
    print(f"Strength:           {strength}")
    
    if args.copy:
        pyperclip.copy(pwd)
        print("\n📋 Password copied to clipboard!")
    else:
        print("(Tip: Use -c to copy to clipboard)\n")

if __name__ == "__main__":
    main()