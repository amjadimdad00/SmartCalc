import math

def calculate(num1, operator, num2=None):

    # Basic Arithmetic
    if operator == "+":
        return num1 + num2

    elif operator == "-":
        return num1 - num2

    elif operator == "*":
        return num1 * num2

    elif operator == "/":
        if num2 == 0:
            return "Error: Cannot divide by zero!"
        return num1 / num2

    elif operator == "//":
        if num2 == 0:
            return "Error: Cannot divide by zero!"
        return num1 // num2

    elif operator == "%":
        if num2 == 0:
            return "Error: Cannot divide by zero!"
        return num1 % num2

    elif operator == "**":
        return num1 ** num2

    # Powers
    elif operator == "square":
        return num1 ** 2

    elif operator == "cube":
        return num1 ** 3

    # Roots
    elif operator == "sqrt":
        if num1 < 0:
            return "Error: Negative square root!"
        return math.sqrt(num1)

    elif operator == "cbrt":
        return math.cbrt(num1)

    # Trigonometry (input in degrees)
    elif operator == "sin":
        return math.sin(math.radians(num1))

    elif operator == "cos":
        return math.cos(math.radians(num1))

    elif operator == "tan":
        if num1 % 180 == 90:
            return "Error: Tangent is undefined!"
        return math.tan(math.radians(num1))

    # Inverse Trigonometry (result in degrees)
    elif operator == "asin":
        if not -1 <= num1 <= 1:
            return "Error: Input must be between -1 and 1!"
        return math.degrees(math.asin(num1))

    elif operator == "acos":
        if not -1 <= num1 <= 1:
            return "Error: Input must be between -1 and 1!"
        return math.degrees(math.acos(num1))

    elif operator == "atan":
        return math.degrees(math.atan(num1))

    # Logarithms
    elif operator == "ln":
        if num1 <= 0:
            return "Error: Number must be positive!"
        return math.log(num1)

    elif operator == "log":
        if num1 <= 0:
            return "Error: Number must be positive!"
        return math.log10(num1)

    elif operator == "log2":
        if num1 <= 0:
            return "Error: Number must be positive!"
        return math.log2(num1)

    # Other Mathematical Operations
    elif operator == "abs":
        return abs(num1)

    elif operator == "fact":
        if num1 < 0 or not num1.is_integer():
            return "Error: Factorial requires a non-negative integer!"
        return math.factorial(int(num1))

    elif operator == "ceil":
        return math.ceil(num1)

    elif operator == "floor":
        return math.floor(num1)

    # Constants
    elif operator == "pi":
        return math.pi

    elif operator == "e":
        return math.e

    else:
        return "Invalid operator!"


# Calculator Loop
def main():
    while True:

        print("\n========== PYTHON SCIENTIFIC CALCULATOR ==========")

        print("""
    Basic:
    +   Addition
    -   Subtraction
    *   Multiplication
    /   Division
    //  Floor Division
    %   Modulus
    **  Power

    Powers & Roots:
    square
    cube
    sqrt
    cbrt

    Trigonometry:
    sin
    cos
    tan
    asin
    acos
    atan

    Logarithms:
    ln
    log
    log2

    Other:
    abs
    fact
    ceil
    floor

    Constants:
    pi
    e
    """)

        operator = input("Choose an operator: ").lower().strip()

        # Single-number operations
        single_operations = [
            "square", "cube", "sqrt", "cbrt",
            "sin", "cos", "tan",
            "asin", "acos", "atan",
            "ln", "log", "log2",
            "abs", "fact", "ceil", "floor",
            "pi", "e"
        ]

        try:
            if operator in single_operations:

                if operator in ["pi", "e"]:
                    result = calculate(0, operator)

                else:
                    num1 = float(input("Enter a number: "))
                    result = calculate(num1, operator)

            else:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))

                result = calculate(num1, operator, num2)

            print(f"\nResult: {result}")

        except ValueError:
            print("Invalid value!")

        except OverflowError:
            print("Error: Result is too large!")

        except ZeroDivisionError:
            print("Error: Cannot divide by zero!")

        except TypeError:
            print("Error: Invalid mathematical operation!")

        choice = input("\nWant to calculate again? (Yes/No): ")

        if choice.lower().strip() != "yes":
            print("\nThanks for using Python Calculator!")
            break

if __name__ == "__main__":
    main()
