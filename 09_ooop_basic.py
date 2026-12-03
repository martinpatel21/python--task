# 1. Car class
class Car:
    def __init__(self, brand, model):
        self.brand, self.model = brand, model
        self.speed = 0

    def accelerate(self):
        self.speed += 10

    def brake(self):
        self.speed = max(0, self.speed - 10)

car = Car("Toyota", "Corolla")
car.accelerate()
car.brake()
print(car.brand, car.model, car.speed)

# 2. BankAccount
class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
        else:
            print("Insufficient balance or invalid amount")

account = BankAccount(1000)
account.deposit(500)
account.withdraw(200)
print(account.balance)

# 3. Student average marks
class Student:
    def __init__(self, name, marks):
        self.name, self.marks = name, marks

    def average(self):
        return sum(self.marks) / len(self.marks) if self.marks else 0

student = Student("Martin", [80, 90, 85])
print(student.name, student.average())

# 4. Rectangle area and perimeter
class Rectangle:
    def __init__(self, length, width):
        self.length, self.width = length, width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)

rectangle = Rectangle(5, 3)
print(rectangle.area(), rectangle.perimeter())

# 5. Employee salary details
class Employee:
    def __init__(self, name, salary):
        self.name, self.salary = name, salary

    def display(self):
        print(f"Employee: {self.name}, Salary: Rs. {self.salary:.2f}")

Employee("Amit", 30000).display()

# 6. Book details
class Book:
    def __init__(self, title, author, price):
        self.title, self.author, self.price = title, author, price

    def display(self):
        print(self.title, self.author, self.price)

Book("Python Basics", "John", 450).display()

# 7. Circle area and circumference
import math
class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def circumference(self):
        return 2 * math.pi * self.radius

circle = Circle(5)
print(circle.area(), circle.circumference())

# 8. Laptop discount
class Laptop:
    def __init__(self, price):
        self.price = price

    def apply_discount(self, percentage):
        if 0 <= percentage <= 100:
            self.price -= self.price * percentage / 100
        return self.price

laptop = Laptop(50000)
print(laptop.apply_discount(10))

# 9. Flight seat booking
class Flight:
    def __init__(self, total_seats):
        self.available_seats = total_seats

    def book_seat(self):
        if self.available_seats > 0:
            self.available_seats -= 1
            print("Seat booked")
        else:
            print("No seats available")

flight = Flight(2)
flight.book_seat()
print(flight.available_seats)

# 10. Shop add and list products
class Shop:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def list_products(self):
        for product in self.products:
            print(product)

shop = Shop()
shop.add_product("Keyboard")
shop.add_product("Mouse")
shop.list_products()
