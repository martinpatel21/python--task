import logging
import re

# 1. Handle division by zero
try:
    a = float(input("Numerator: "))
    b = float(input("Denominator: "))
    print(a / b)
except ZeroDivisionError:
    print("Cannot divide by zero")

# 2. Handle invalid integer input
try:
    number = int(input("Enter an integer: "))
    print(number)
except ValueError:
    print("Invalid integer")

# 3. Handle file not found
try:
    with open("missing_file.txt", "r", encoding="utf-8") as file:
        print(file.read())
except FileNotFoundError:
    print("File not found")

# 4. Multiple exception blocks
try:
    values = [10, 20, 30]
    index = int(input("Index: "))
    print(values[index])
except ValueError:
    print("Enter a valid integer")
except IndexError:
    print("Index is outside the list")

# 5. finally for resource cleanup
file = None
try:
    file = open("cleanup_demo.txt", "w", encoding="utf-8")
    file.write("Resource cleanup example")
finally:
    if file is not None:
        file.close()

# 6. Custom exception for age below 18
class InvalidAgeError(Exception):
    pass

try:
    age = int(input("Age: "))
    if age < 18:
        raise InvalidAgeError("Age must be 18 or above")
    print("Valid age")
except (ValueError, InvalidAgeError) as error:
    print(error)

# 7. Handle IndexError
items = ["Python", "Java", "C++"]
try:
    print(items[10])
except IndexError:
    print("List index does not exist")

# 8. Handle possible input and arithmetic errors
try:
    x = float(input("First number: "))
    y = float(input("Second number: "))
    print("Division:", x / y)
except ValueError:
    print("Please enter numeric values")
except ZeroDivisionError:
    print("Second number cannot be zero")
except Exception as error:
    print("Unexpected error:", error)

# 9. Log errors to a file
logging.basicConfig(filename="errors.log", level=logging.ERROR)
try:
    result = 10 / 0
except ZeroDivisionError:
    logging.exception("Division by zero occurred")
    print("Error recorded in errors.log")

# 10. Validate email and raise exception
def validate_email(email):
    pattern = r"^[\w.-]+@[\w.-]+\.[A-Za-z]{2,}$"
    if not re.match(pattern, email):
        raise ValueError("Invalid email address")
    return True

try:
    email = input("Email: ")
    validate_email(email)
    print("Valid email")
except ValueError as error:
    print(error)
