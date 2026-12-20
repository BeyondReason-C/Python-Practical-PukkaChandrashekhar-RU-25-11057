# Name      : Pukka Chandrashekhar
# Roll No.  : RU-25-11057 (ERP ID)
# Unit      : Unit 2 - Python Collections, Modules & Functions
# Question  : 2.3 - Fault-Tolerant Scientific Calculator & Logger
"""
Modular scientific calculator using the math module with complete
try-except-else-finally handling, custom exceptions, an in-memory
history log and an audit status printed from the `finally` block.
"""

import math


# ------------------------------------------------------------ custom errors
class CalculatorError(Exception):
    """Base class for calculator specific errors."""


class NegativeSqrtError(CalculatorError):
    """Raised when the square root of a negative number is requested."""


class LogDomainError(CalculatorError):
    """Raised when log is requested for zero / negative numbers or a bad base."""


class UndefinedTangentError(CalculatorError):
    """Raised for tan(90 + 180k degrees)."""


# ------------------------------------------------------------ state
history = []                                       # list of dicts: valid calculations
audit = {"attempted": 0, "successful": 0, "failed": 0}


# ------------------------------------------------------------ input helper
def read_number(prompt):
    raw = input(prompt).strip()
    try:
        return float(raw)
    except ValueError:
        raise ValueError(f"'{raw}' is not a valid number.")


# ------------------------------------------------------------ operations
def add(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b
def divide(a, b): return a / b                    # ZeroDivisionError raised by Python


def power(a, b):
    return math.pow(a, b)                         # OverflowError / ValueError when invalid


def square_root(x):
    if x < 0:
        raise NegativeSqrtError(f"Cannot take the square root of negative number {x:g}.")
    return math.sqrt(x)


def logarithm(x, base):
    if x <= 0:
        raise LogDomainError("Logarithm is defined only for positive numbers.")
    if base <= 0 or base == 1:
        raise LogDomainError("Log base must be positive and not equal to 1.")
    return math.log(x, base)


def trig(name, degrees):
    radians = math.radians(degrees)
    if name == "sin":
        return math.sin(radians)
    if name == "cos":
        return math.cos(radians)
    if (degrees - 90) % 180 == 0:
        raise UndefinedTangentError(f"tan({degrees:g} deg) is undefined.")
    return math.tan(radians)


BINARY = {"1": ("+", add), "2": ("-", subtract), "3": ("*", multiply), "4": ("/", divide), "5": ("^", power)}

MENU = """
-------------------------------------------------
        SCIENTIFIC CALCULATOR  (with logger)
-------------------------------------------------
  1. Add            2. Subtract       3. Multiply
  4. Divide         5. Power (a^b)    6. Square root
  7. Logarithm      8. sin (degrees)  9. cos (degrees)
 10. tan (degrees) 11. Show history   0. Exit
-------------------------------------------------"""


def calculate(choice):
    """Perform the chosen operation; returns (expression_text, result)."""
    if choice in BINARY:
        symbol, func = BINARY[choice]
        a = read_number("  Enter first number : ")
        b = read_number("  Enter second number: ")
        return f"{a:g} {symbol} {b:g}", func(a, b)
    if choice == "6":
        x = read_number("  Enter number: ")
        return f"sqrt({x:g})", square_root(x)
    if choice == "7":
        x = read_number("  Enter number: ")
        base = read_number("  Enter base (10 for common log, 2.71828 for ln): ")
        return f"log base {base:g} of {x:g}", logarithm(x, base)
    name = {"8": "sin", "9": "cos", "10": "tan"}[choice]
    angle = read_number("  Enter angle in degrees: ")
    return f"{name}({angle:g} deg)", trig(name, angle)


def show_history():
    if not history:
        print("  No calculations recorded yet.")
        return
    print(f"\n  {'#':<4}{'Expression':<32}{'Result':>18}")
    print("  " + "-" * 54)
    for entry in history:
        print(f"  {entry['id']:<4}{entry['expr']:<32}{entry['result']:>18.6g}")


def main():
    while True:
        print(MENU)
        choice = input("Enter choice: ").strip()
        if choice == "0":
            print("Goodbye!")
            break
        if choice == "11":
            show_history()
            continue
        if choice not in [str(i) for i in range(1, 11)]:
            print("  Invalid choice. Please select 0-11.")
            continue

        audit["attempted"] += 1
        try:
            expr, result = calculate(choice)
        except ZeroDivisionError:
            audit["failed"] += 1
            print("  Math error: division by zero is not allowed.")
        except OverflowError:
            audit["failed"] += 1
            print("  Math error: the result is too large to represent (overflow).")
        except ValueError as err:
            audit["failed"] += 1
            print(f"  Value error: {err}")
        except CalculatorError as err:
            audit["failed"] += 1
            print(f"  {type(err).__name__}: {err}")
        else:                                       # runs only when no exception occurred
            audit["successful"] += 1
            history.append({"id": len(history) + 1, "expr": expr, "result": result})
            print(f"  Result: {expr} = {result:.10g}")
        finally:                                    # always runs
            print(f"  [AUDIT] attempted={audit['attempted']} | successful={audit['successful']} "
                  f"| failed={audit['failed']} | history entries={len(history)}")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram terminated.")
