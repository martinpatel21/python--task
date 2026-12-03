# 1. Create and import a custom math module
# Save this function in my_math.py:
# def add(a, b):
#     return a + b
# Then run this code from another file in the same folder:
# import my_math
# print(my_math.add(10, 20))

# 2. Custom string module
# Save in string_tools.py:
# def reverse_text(text):
#     return text[::-1]
# def uppercase_text(text):
#     return text.upper()
# Use:
# import string_tools
# print(string_tools.reverse_text("Python"))
# print(string_tools.uppercase_text("Python"))

# 3. Generate five random integers
import random
print([random.randint(1, 100) for _ in range(5)])

# 4. Current date and time
from datetime import datetime
print(datetime.now())

# 5. Factorial using math module
import math
number = int(input("Number: "))
print(math.factorial(number))

# 6. Create shapes package
# Folder structure:
# shapes/
#     __init__.py
#     circle.py
#     rectangle.py
# circle.py:
# import math
# def area(radius):
#     return math.pi * radius ** 2
# rectangle.py:
# def area(length, width):
#     return length * width
# Use:
# from shapes.circle import area as circle_area
# from shapes.rectangle import area as rectangle_area
# print(circle_area(5))
# print(rectangle_area(4, 6))

# 7. Import multiple functions from one module
# If calculator.py contains add() and subtract():
# from calculator import add, subtract
# print(add(10, 5))
# print(subtract(10, 5))

# 8. Shuffle a list
items = [1, 2, 3, 4, 5]
random.shuffle(items)
print(items)

# 9. Difference between two dates
from datetime import date
date1 = date(2026, 1, 1)
date2 = date(2026, 12, 31)
print(abs((date2 - date1).days), "days")

# 10. List files in a directory
import os
directory = "."
for filename in os.listdir(directory):
    print(filename)
