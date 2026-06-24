# JS imports are import { thing } from library
# Python imports are from library import thing

from pprint import pprint
import math
from decimal import Decimal
# Variables

# let some_var = "Something"
some_var: str = "Something"

# Python strings
some_string: str = "Strings in python work very similarly to JS"
some_string_too: str = 'You can use single quotes or double quotes'
some_str_literal: str = """If you want to have break returns in your string:



You need to use triple quotes or triple half quotes.
"""
# print(some_str_literal)

# print("Python has like 3 ways to format strings!")
# print(f"You can use f-strings: {math.pi}")
# print("You can use the old % formatting:")
# print("%s" % math.tau)
# print("You can also use str.format():")
# print("{:f}".format(math.e))

some_float: float = 3.141592 # An approximation of pi
# print(0.1 + 0.2) # Floats work just how you remember!
some_int: int = 3 # A worse approximation of pi.
# print(f"https://{0.1 + 0.2}.com")
some_complex_number: complex = 3 + 4j
some_decimal_number: Decimal = Decimal(1) / Decimal(10) + Decimal(2) / Decimal(10)
# print(some_decimal_number)

# Booleans!

some_expression: bool = (0.1 + 0.2) == 0.3
# print(some_expression)
some_bool: bool = True
not_some_bool: bool = False

# Python doesn't have ===, just ==

# print("is this" not in ["is", "this", "is this"])
# print("foo" in "football")
# print("bar" in "footbal")

# a = {
#     "key": "value"
# }

# b = {
#     "key": "value"
# }

# print(a is b)

# Lists

some_list: list = [
    "This is basically an array.",
    "It has the same syntax and everything."
]
some_list.append("some new value")
some_list.append(math.pi)

primo_list: list[int] = [
    2, 3, 5, 7, 11, 13, 17, 19, 23,
    29, 31, 37, 41, 43, 47, 53, 59,
]

# Python has very flexible notation for list slicing
# print(primo_list[-1 : -10 : -2])
# This is a potential footgun, but very powerful.

# Dictionaries are like objects

some_dict: dict = {
    "key": "value",
    "hashable": "In practice, this means your keys are going to be strings.",
    True: "<-- this is a valid key, but please don't.",
    1024: "This is also a valid key, and again: Please don't.",
}

# pprint(some_dict)
# print(some_dict["hashable"])

#  Nullish values (there's only one.)
some_none: None = None

# for prime in primo_list:
#     print(prime)

# print("This is not in the for loop")

def say_hello(name: str = "world"):
    return f"Hello {name}"

# print("this is no longer in the function")
# print(say_hello("Grizelle"))

# import this
