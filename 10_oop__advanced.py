# 1. Animal base class with Dog and Cat
class Animal:
    def speak(self):
        print("Animal makes a sound")

class Dog(Animal):
    def speak(self):
        print("Dog barks")

class Cat(Animal):
    def speak(self):
        print("Cat meows")

Dog().speak()
Cat().speak()

# 2. Vehicle -> Car -> ElectricCar
class Vehicle:
    def move(self):
        print("Vehicle moves")

class Car(Vehicle):
    def drive(self):
        print("Car is driving")

class ElectricCar(Car):
    def charge(self):
        print("Electric car is charging")

ElectricCar().charge()

# 3. Method overriding
class Parent:
    def show(self):
        print("Parent method")

class Child(Parent):
    def show(self):
        print("Child method")

Child().show()

# 4. Multiple inheritance
class Camera:
    def take_photo(self):
        print("Photo captured")

class Phone:
    def make_call(self):
        print("Calling")

class SmartPhone(Camera, Phone):
    pass

device = SmartPhone()
device.take_photo()
device.make_call()

# 5. Polymorphic function for shapes
class Shape:
    def area(self):
        raise NotImplementedError

class Rectangle(Shape):
    def __init__(self, length, width):
        self.length, self.width = length, width

    def area(self):
        return self.length * self.width

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius ** 2

def print_area(shape):
    print(shape.area())

print_area(Rectangle(4, 5))
print_area(Circle(3))

# 6. SavingsAccount and CurrentAccount
class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

class SavingsAccount(BankAccount):
    def add_interest(self, rate):
        self.balance += self.balance * rate / 100

class CurrentAccount(BankAccount):
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount

savings = SavingsAccount(1000)
savings.add_interest(5)
current = CurrentAccount(1000)
current.withdraw(200)
print(savings.balance, current.balance)

# 7. Private attributes with getter and setter
class Person:
    def __init__(self, age):
        self.__age = age

    def get_age(self):
        return self.__age

    def set_age(self, age):
        if age >= 0:
            self.__age = age

person = Person(20)
person.set_age(21)
print(person.get_age())

# 8. Teacher and Student inheritance
class PersonBase:
    def __init__(self, name):
        self.name = name

class Teacher(PersonBase):
    def teach(self):
        print(self.name, "is teaching")

class Student(PersonBase):
    def study(self):
        print(self.name, "is studying")

Teacher("Mr. Patel").teach()
Student("Martin").study()

# 9. MusicPlayer and Spotify override
class MusicPlayer:
    def play(self):
        print("Playing audio")

class Spotify(MusicPlayer):
    def play(self):
        print("Playing music on Spotify")

Spotify().play()

# 10. Use of super()
class ParentClass:
    def __init__(self, name):
        self.name = name

class ChildClass(ParentClass):
    def __init__(self, name, age):
        super().__init__(name)
        self.age = age

child = ChildClass("Martin", 20)
print(child.name, child.age)
