"""
scalar data types:
- string
- float
- ...

"singular" data types

---

collection data types:
- array: fixed collection. Once the size is defined (once it's declared), cannot grow or shrink.
    It can be accessed by index.
- list: like an array, but it can grow or shrink.
- tuple: immutable collection, cannot be modified. It can accessed by index
- set: collection of unique items. Can grow and shrink. Cannot be accessed by index.
- dictionary (hash map): collection of key-value pairs. It can be access by keys.

"plural" data types
"""

mylist: list[int] = [1, 2, 2, 2, 5]
#               i   0  1  2  3  4
#                          -2  -1
# store length of array
# `len` returns the size of a collection
size = len(mylist)

# print(size)

# accessing array
num = mylist[-1]

# print(num)

print(mylist)

# add element to a list
mylist.append(10)

print(mylist)

# remove last element
mylist.pop()

print(mylist)

# deletes an item at specified position,
#! but it's an expensive operation. Do not use
# del mylist[0]

# print(mylist)

mylist[0] = 20

print(mylist)

mytuple: tuple[str, str] = ("Charlie", "Stark")

first = mytuple[0]

print(first)

# cannot add items to a tuple
# mytuple[0] = "Thorfinn"

# sets do not store repeated values
myset: set[int] = {1, 2, 2, 2}

print(myset)

# a map of a person to its values
dictionary: dict[str, int] = {"Iker": 18, "Gael": 18, "Neto": 26, "Yiyi": 23}

print(dictionary)

# dictionaries are accessed by its keys
iker_age = dictionary["Iker"]
gael_age = dictionary["Gael"]

print(iker_age)
print(gael_age)

"""
iteration
"""

for i in range(len(mylist)):
    num = mylist[i]

    # print(num)

for num in mylist:
    print(num)

print(mylist)

# while the list is not empty
while len(mylist) > 0:
    mylist.pop()

    print(mylist)
