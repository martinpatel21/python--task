# 1. Print numbers 1 to 10
for number in range(1, 11):
    print(number)

# 2. Multiplication table
number = int(input("Enter number: "))
for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")

# 3. Factorial using loop
number = int(input("Enter number: "))
factorial = 1
if number < 0:
    print("Factorial is not defined for negative numbers")
else:
    for i in range(1, number + 1):
        factorial *= i
    print(factorial)

# 4. First N Fibonacci numbers
n = int(input("How many terms? "))
a, b = 0, 1
for _ in range(max(0, n)):
    print(a, end=" ")
    a, b = b, a + b
print()

# 5. Check prime number
number = int(input("Enter number: "))
is_prime = number >= 2
for i in range(2, int(number ** 0.5) + 1):
    if number % i == 0:
        is_prime = False
        break
print("Prime" if is_prime else "Not prime")

# 6. Reverse a number
number = int(input("Enter number: "))
sign = -1 if number < 0 else 1
reversed_number = int(str(abs(number))[::-1]) * sign
print(reversed_number)

# 7. Count digits
number = int(input("Enter number: "))
print(len(str(abs(number))))

# 8. Sum of even numbers from 1 to 100
total = 0
for number in range(2, 101, 2):
    total += number
print(total)

# 9. Pyramid pattern
rows = int(input("Number of rows: "))
for i in range(1, rows + 1):
    print(" " * (rows - i) + "* " * i)

# 10. All divisors of a number
number = int(input("Enter positive number: "))
if number > 0:
    for i in range(1, number + 1):
        if number % i == 0:
            print(i)
else:
    print("Enter a positive number")
