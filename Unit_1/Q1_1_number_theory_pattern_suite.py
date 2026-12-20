# Name      : Pukka Chandrashekhar
# Roll No.  : RU-25-11057 (ERP ID)
# Unit      : Unit 1 - Python Fundamentals, Strings & Tuples
# Question  : 1.1 - Menu-Driven Number Theory & Pattern Suite
"""
Menu-driven console program demonstrating data types, type casting,
operators, loops (while / for), conditionals (if-elif-else) and jump
statements (break / continue / pass).

Options
  1. Prime factors & prime check
  2. Armstrong & Palindrome verification
  3. GCD / LCM calculation
  4. Nested-loop numeric pyramid
  5. (Reserved for a future feature - placeholder using `pass`)
  6. Exit (uses `break`)
"""


def show_data_type_demo():
    """Small demo of Python data types and explicit type casting."""
    print("=" * 60)
    print("  DATA TYPES & TYPE CASTING DEMO")
    print("=" * 60)
    a, b, c, d, e = 42, 3.14, "7", True, 2 + 3j
    for label, value in (("int", a), ("float", b), ("str", c), ("bool", d), ("complex", e)):
        print(f"  {label:<8}: {value!r:<8} -> type = {type(value).__name__}")
    print(f"  int('7') + 42      = {int(c) + a}   (str -> int)")
    print(f"  float(42)          = {float(a)}   (int -> float)")
    print(f"  int(3.14)          = {int(b)}   (float -> int, truncates)")
    print(f"  str(3.14) + '!'    = {str(b) + '!'}   (float -> str)")
    print(f"  bool(0), bool(5)   = {bool(0)}, {bool(5)}   (int -> bool)")
    print()


def read_int(prompt, minimum=None, maximum=None):
    """Read an integer with explicit type casting and validation."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)                      # explicit type casting str -> int
        except ValueError:
            print("  Invalid input! Please enter a whole number (e.g. 25).")
            continue
        if minimum is not None and value < minimum:
            print(f"  Number must be at least {minimum}.")
            continue
        if maximum is not None and value > maximum:
            print(f"  Number must be at most {maximum}.")
            continue
        return value


# ---------------------------------------------------------------- Option 1
def prime_factors(n):
    """Return list of prime factors of n using trial division."""
    factors = []
    divisor = 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        divisor += 1
    if n > 1:
        factors.append(n)
    return factors


def option_prime():
    n = read_int("  Enter an integer (>= 2): ", minimum=2)
    factors = prime_factors(n)
    expression = " x ".join(str(f) for f in factors)
    print(f"  Prime factors of {n}: {factors}")
    print(f"  Factorisation     : {n} = {expression}")
    if len(factors) == 1:
        print(f"  Result            : {n} is a PRIME number.")
    else:
        print(f"  Result            : {n} is a COMPOSITE number.")


# ---------------------------------------------------------------- Option 2
def is_armstrong(n):
    digits = str(n)
    power = len(digits)
    total = 0
    for ch in digits:
        total += int(ch) ** power
    return total == n


def is_palindrome(n):
    text = str(n)
    reversed_number = 0
    temp = n
    while temp > 0:                               # reverse using % and //
        reversed_number = reversed_number * 10 + temp % 10
        temp //= 10
    return text == str(reversed_number)


def option_armstrong_palindrome():
    n = read_int("  Enter a non-negative integer: ", minimum=0)
    print(f"  {n} is {'an' if is_armstrong(n) else 'NOT an'} Armstrong number.")
    print(f"  {n} is {'a' if is_palindrome(n) else 'NOT a'} Palindrome number.")


# ---------------------------------------------------------------- Option 3
def gcd(a, b):
    """Euclid's algorithm using the modulus operator."""
    while b != 0:
        a, b = b, a % b
    return a


def option_gcd_lcm():
    a = read_int("  Enter first positive integer : ", minimum=1)
    b = read_int("  Enter second positive integer: ", minimum=1)
    g = gcd(a, b)
    lcm = (a * b) // g                            # LCM = (a * b) / GCD
    print(f"  GCD({a}, {b}) = {g}")
    print(f"  LCM({a}, {b}) = {lcm}")
    print(f"  Check: GCD x LCM = {g * lcm}  and  a x b = {a * b}  ->  {g * lcm == a * b}")


# ---------------------------------------------------------------- Option 4
def option_pyramid():
    rows = read_int("  Number of rows (1-15): ", minimum=1, maximum=15)
    print()
    for i in range(1, rows + 1):                  # outer loop: each row
        line = " " * (3 * (rows - i))             # leading spaces for centring
        for k in range(1, i + 1):                 # inner loop: ascending numbers
            line += f"{k:^3}"
        for k in range(i - 1, 0, -1):             # inner loop: descending numbers
            line += f"{k:^3}"
        print("  " + line)


# ---------------------------------------------------------------- Main
MENU = """
------------------------------------------------------------
        NUMBER THEORY & PATTERN SUITE  (Main Menu)
------------------------------------------------------------
  1. Prime factors & prime check
  2. Armstrong & Palindrome verification
  3. GCD / LCM calculation
  4. Numeric pyramid pattern
  5. Future option (coming soon)
  6. Exit
------------------------------------------------------------"""


def main():
    show_data_type_demo()
    while True:
        print(MENU)
        choice = input("Enter your choice (1-6): ").strip()

        if choice not in ("1", "2", "3", "4", "5", "6"):
            print("  Invalid choice! Please select a number between 1 and 6.")
            continue                              # re-prompt on invalid choice

        if choice == "1":
            option_prime()
        elif choice == "2":
            option_armstrong_palindrome()
        elif choice == "3":
            option_gcd_lcm()
        elif choice == "4":
            option_pyramid()
        elif choice == "5":
            print("  This feature will be added in a future version.")
            pass                                  # placeholder for a future option
        else:
            print("  Thank you for using the suite. Goodbye!")
            break                                 # exit the menu loop


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\n  Program terminated. Goodbye!")
