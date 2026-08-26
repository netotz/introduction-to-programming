# documentation strings
"""
This text
is multi-line
and to document objects, functions, etc.
"""


def subtract_nums(num1: int, num2: int) -> None:
    """
    homework #1

    Define a function that subtracts 2 numbers and prints the result.
    However, if the result is 0,
    it should print the message `"zero"` and not the number `0`
    """
    result = num1 - num2

    if result == 0:
        print("zero")
        return

    print(result)


# subtract_nums(1, 1)
# subtract_nums(2, 1)

# else != return

# number = input("Give me a number:")
# print(number)
# we'll see terminal input later


# function signature: shows its types and how to call it
def calculate(num1: int, num2: int, operator: str) -> int:
    """
    Define a function that takes 2 numbers and an operator,
    then returns the result of applying that operator to those numbers.
    The function should not break for invalid mathematical operations (such as dividing by zero)

    An operator is the sign of a mathematical operation,
    for example "+" for addition, "-" for subtraction,
    "*" for multiplication,

    Lessons:
    - abstraction
    """
    # default value
    result = 0

    # compare values
    if operator == "+":
        result = num1 + num2
    # else if
    elif operator == "-":
        result = num1 - num2
    elif operator == "*":
        result = num1 * num2
    elif operator == "/" and num2 != 0:
        result = num1 / num2

    # print(result)
    return result


result1 = calculate(1, 0, "/")
print(result1)

# Python is a dynamically typed language
# it assumes data types
# solution: type hints or annotations
# other langs like C or C# are statically typed

# henceforth, all code should be typed and all functions should return a value when applicable

# basic boolean operators
# AND (&&): all conditions MUST be true
# OR (||): any condition MUST be true
