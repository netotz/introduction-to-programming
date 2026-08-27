"""
Exercises for reviewing sessions 1-4.

Instructions:
1. Read the function description.
2. Replace ``pass`` with your solution.
3. Uncomment the example calls to test your work.
4. Think about edge cases to avoid errors.

Try to solve the exercises in order. They start with values and functions,
then move through conditionals, recursion, and collections.
"""

# --- Values, arithmetic, and functions -------------------------------------


def rectangle_area(width: float, height: float) -> float:
    """
    Return the area of a rectangle.
    """
    pass


# print(rectangle_area(4.0, 2.5))


def is_even(number: int) -> bool:
    """
    Return True when number is even, otherwise return False.

    Hint: the modulo operator ``%`` gives the remainder after division.
    """
    pass


# print(is_even(8))
# print(is_even(7))


def larger_number(first: int, second: int) -> int:
    """
    Return the larger number. Return either one when they are equal.
    """
    pass


# print(larger_number(12, 9))


# --- Conditionals -----------------------------------------------------------


def describe_temperature(celsius: float) -> str:
    """
    Return ``cold``, ``mild``, or ``hot``.

    Use these rules:
    - below 10: ``cold``
    - 10 through 24: ``mild``
    - 25 or above: ``hot``
    """
    pass


# print(describe_temperature(8))
# print(describe_temperature(20))
# print(describe_temperature(30))


def calculate_discount(price: float, is_student: bool) -> float:
    """
    Return price with a 20% discount for students, otherwise unchanged.
    """
    pass


# print(calculate_discount(50.0, True))
# print(calculate_discount(50.0, False))


# --- Lists, tuples, sets, and dictionaries ---------------------------------


def first_and_last(numbers: list[int]) -> tuple[int, int]:
    """
    Return a tuple containing the first and last list items.
    """
    pass


# print(first_and_last([4, 8, 15, 16]))


def append_item(items: list[str], new_item: str) -> list[str]:
    """
    Append item to items and return the updated list.
    """
    pass


# values = ["red", "green"]
# print(append_item(values, "blue"))


def count_long_words(words: list[str]) -> int:
    """
    Return how many words contain at least 5 characters.
    """
    pass


# print(count_long_words(["cat", "school", "book", "python"]))  # 2


def oldest_person(ages: dict[str, int]) -> str:
    """
    Return the name with the greatest age in ages.
    """
    # iterate keys
    for name in ages:
        pass


# classmates = {"Mina": 17, "Leo": 18, "Sam": 16}
# print(oldest_person(classmates))  # Leo

# --- Recursion --------------------------------------------------------------


def count_down(number: int) -> None:
    """
    Print number down to 1, one number per line.

    For 0 or a negative number, print nothing. Remember the base case.
    """
    pass


# count_down(3)


def sum_to(number: int) -> int:
    """
    Return 1 + 2 + ... + number using recursion.

    You may assume number is not negative.
    """
    pass


# print(sum_to(5))  # 15


"""
Create a custom Fibonacci sequence by modifying these two rules:

1. Choose the two starting numbers.
2. Choose a simple rule for calculating every later number from previous results.

For example, you could use these rules:

    starts with 3 and 5
    every later number: the previous two numbers added together, plus 2

This would result in the mathematical formulas:

    g(0) = 3
    g(1) = 5
    g(n) = g(n - 1) + g(n - 2) + 2

This would create the sequence:

    3, 5, 10, 17, 29, ...

3. Define the mathematical formula of your custom sequence.
4. Write the first few numbers of the sequence.
5. Define a function that returns the number of your sequence at a given position or index.
"""
