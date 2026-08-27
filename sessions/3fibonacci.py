"""
Fibonacci is a sequence of numbers
starts with 0 and 1
the previous 2 numbers are added for the next number
f = 0 1 1 2 3 5 8 13 21 34 ...
n = 0 1 2 3 4 5 6  7  8  9 ... (index)

sequences of numbers -> general
Fibonacci -> particular

Ikernacci
starts with 1 and 1 and 1
the previous 3 numbers are added
i = 1 1 1 3 5 9 ...

get_nth_fibonnaci(4) -> 3

f(n) = f(n - 1) + f(n - 2)
you need previous results

f(8) = f(7) + f(6)
f(7) = f(6) + f(5)
f(6) = f(5) + f(4)
f(5) = f(4) + f(3)
...
f(2) = f(1) + f(0)
base cases
f(1) = 1
f(0) = 0

f(245) = f(244) + f(243)
f(244) = ...
...
until base cases
"""

# 4th, fourth, etc


def get_nth_fibonnaci(nth: int) -> int:
    """
    Returns the Fibonacci number at position `nth` (0-indexed).
    """
    # base cases
    if nth == 0:
        return 0

    if nth == 1:
        return 1

    # recursive case
    # recurrence relation
    return get_nth_fibonnaci(nth - 1) + get_nth_fibonnaci(nth - 2)


# recursion is when a function calls itself,
# or depends on the results of calling itself with different arguments

fibnum = get_nth_fibonnaci(100)
print(fibnum)

"""
this Fibonacci algorithm has exponential growth, or exponential complexity
"""

# emergence: simple properties together create complex systems
