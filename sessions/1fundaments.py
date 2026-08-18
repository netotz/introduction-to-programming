# number = 1
# print(number)


# define function
# prints a number
# number -> argument (input), local variables
def print_number(number):
    print(number)


# print_number(0)


x = 1
# print_number(x)

y = 1.55
z = 0.8

text = "text"

is_thursday = True
is_friday = False

# basic data types:
# - integer (1,0, etc)
# - floats (1.1, 0.8)
# - string ("abc")
# - boolean (True | False)


def print_text(text):
    print(text)


# print_text("hello world")

myname = "Brad Pitt"
# print_text(myname)


def print_day():
    # hardcoded
    print("Thursday")


# print_day()


def print_names(name1, name2):
    print(name1)
    print(name2)


# print_names("Iker", "Gael")


def print_names_and_day(name1, name2):
    print_names(name1, name2)
    print_day()


# print_names_and_day("Ernesto", "Anabel")


# adds two numbers and prints the result
def add_numbers(num1, num2):
    result = num1 + num2
    # subtract -
    # multiply *
    # divide /
    print(result)


# add_numbers(10, 5)


def divide_numbers(num1, num2):
    # compare values
    # if this is true
    ## 5 == 0?
    if num2 == 0:
        # then do this
        print("Cannot divide by zero")
        # early return
        return

    result = num1 / num2
    print(result)


# divide_numbers(4, 0)
# divide_numbers(10, 5)

# define a function that prints any text
# except "fight club"


def print_word(word):
    if word == "fight club":
        return

    print(word)


print_word("hola")
print_word("fight club")
