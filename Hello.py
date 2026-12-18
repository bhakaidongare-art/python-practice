print("Hello, World!")
print("My name is Vaishnavi")
print("I am learning Python")
name = "Vaishnavi"
age = 20
course = "Python"

print(name)
print(age)
print(course)
# Python Data Types

name = "Vaishnavi"
age = 20
percentage = 85.5
is_student = True

print(name)
print(age)
print(percentage)
print(is_student)

print(type(name))
print(type(age))
print(type(percentage))
print(type(is_student))
a = 10
b = 5
# Python While Loop

i = 1

while i <= 5:
    print(i)
    i += 1
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a % b)
# Python Input

name = input("Enter your name: ")
age = input("Enter your age: ")

print("My name is", name)
print("My age is", age)
# Python If-Else

age = 18

if age >= 18:
    print("You are eligible to vote")
else:
    print("You are not eligible to vote")
# Python For Loop

for i in range(1, 6):
    print(i)
# Python Lists

fruits = ["Apple", "Banana", "Mango", "Orange"]

print(fruits)

print(fruits[0])
print(fruits[1])
print(fruits[2])

fruits.append("Grapes")

print(fruits)
# Python Tuples

colors = ("Red", "Blue", "Green", "Yellow")

print(colors)

print(colors[0])
print(colors[1])
print(colors[2])

print(len(colors))
# Python Sets

fruits = {"Apple", "Banana", "Mango", "Orange"}

print(fruits)

# Add new item
fruits.add("Grapes")
print(fruits)

# Remove item
fruits.remove("Banana")
print(fruits)

# Find total items
print(len(fruits))
# Python Dictionaries

student = {
    "name": "Vaishnavi",
    "age": 20,
    "course": "Python",
    "city": "Maharashtra"
}

print(student)

# Access values
print(student["name"])
print(student["age"])

# Add new item
student["college"] = "My College"

print(student)

# Update value
student["age"] = 21

print(student)
# Python Functions

def greet():
    print("Hello Vaishnavi!")
    print("Welcome to Python Programming")

greet()
greet()
# Function with Parameters

def student(name, age):
    print("My name is", name)
    print("My age is", age)

student("Vaishnavi", 20)
student("Rahul", 21)
# Python Return Statement

def add(a, b):
    return a + b

result = add(10, 20)

print("Addition is:", result)

def multiply(a, b):
    return a * b

answer = multiply(5, 4)

print("Multiplication is:", answer)
# Python Strings

name = "Vaishnavi"

print(name)

# Convert to uppercase
print(name.upper())

# Convert to lowercase
print(name.lower())

# Find string length
print(len(name))

# Replace text
print(name.replace("Vaishnavi", "Student"))

# Access first character
print(name[0])
# Python String Slicing

name = "Vaishnavi Dongare"

print(name[0:5])

print(name[0:9])

print(name[10:])

print(name[:9])

print(name[-7:])

print(name[::-1])
# Python List Methods

fruits = ["Apple", "Banana", "Mango"]

# Add item
fruits.append("Orange")
print(fruits)

# Insert item
fruits.insert(1, "Grapes")
print(fruits)

# Remove item
fruits.remove("Banana")
print(fruits)

# Sort list
fruits.sort()
print(fruits)

# Count items
print(len(fruits))
# Python Dictionary Methods

student = {
    "name": "Vaishnavi",
    "age": 20,
    "course": "Python"
}

# Display all keys
print(student.keys())

# Display all values
print(student.values())

# Display key-value pairs
print(student.items())

# Add new item
student["city"] = "India"
print(student)

# Update value
student.update({"age": 21})
print(student)

# Remove item
student.pop("course")
print(student)
# Python Modules

import math

# Square root
print(math.sqrt(25))

# Power
print(math.pow(2, 3))

# Find maximum number
numbers = [10, 20, 30, 40]
print(max(numbers))

# Find minimum number
print(min(numbers))

# Generate random number
import random
print(random.randint(1, 100))
# Python Exception Handling

try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    result = num1 / num2

    print("Result:", result)

except ZeroDivisionError:
    print("Cannot divide by zero!")

except ValueError:
    print("Please enter valid numbers!")

finally:
    print("Program completed.")
# Python File Handling

# Write into a file
with open("student.txt", "w") as file:
    file.write("My name is Vaishnavi\n")
    file.write("I am learning Python")

# Read the file
with open("student.txt", "r") as file:
    content = file.read()

print(content)
# Python OOP - Class and Object

class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Student Name:", self.name)
        print("Student Age:", self.age)


student1 = Student("Vaishnavi", 20)

student1.display()
# Python Inheritance

class Animal:
    def eat(self):
        print("Animals can eat")

class Dog(Animal):
    def bark(self):
        print("Dog can bark")

dog1 = Dog()

dog1.eat()
dog1.bark()
# Python Polymorphism

class Dog:
    def sound(self):
        print("Dog barks")

class Cat:
    def sound(self):
        print("Cat meows")

class Cow:
    def sound(self):
        print("Cow moos")

animals = [Dog(), Cat(), Cow()]

for animal in animals:
    animal.sound()
# Python Encapsulation

class Student:

    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks

    def display(self):
        print("Student Name:", self.name)
        print("Student Marks:", self.__marks)

    def update_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Invalid marks!")

student1 = Student("Vaishnavi", 85)

student1.display()

student1.update_marks(90)

student1.display()
# Python Abstraction

from abc import ABC, abstractmethod

class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass

class Car(Vehicle):

    def start(self):
        print("Car is starting")

class Bike(Vehicle):

    def start(self):
        print("Bike is starting")

car = Car()
bike = Bike()

car.start()
bike.start()
# Python Lambda Functions

# Addition
add = lambda a, b: a + b
print("Addition:", add(10, 20))

# Multiplication
multiply = lambda a, b: a * b
print("Multiplication:", multiply(5, 4))

# Square
square = lambda x: x * x
print("Square:", square(5))

# Even or Odd
check = lambda x: "Even" if x % 2 == 0 else "Odd"
print(check(10))
# Python Map, Filter and Reduce

from functools import reduce

numbers = [1, 2, 3, 4, 5, 6]

# Map - Multiply each number by 2
result = list(map(lambda x: x * 2, numbers))
print("Map:", result)

# Filter - Get even numbers
even = list(filter(lambda x: x % 2 == 0, numbers))
print("Filter:", even)

# Reduce - Calculate total
total = reduce(lambda x, y: x + y, numbers)
print("Reduce:", total)
# Python List Comprehension

# Create a list of numbers
numbers = [1, 2, 3, 4, 5]

# Square of numbers
squares = [x * x for x in numbers]
print("Squares:", squares)

# Even numbers
even = [x for x in numbers if x % 2 == 0]
print("Even Numbers:", even)

# Create a list of fruits
fruits = ["apple", "banana", "mango"]

uppercase_fruits = [fruit.upper() for fruit in fruits]
print("Fruits:", uppercase_fruits)
# Python Modules and Packages

import math
import random
import datetime

# Math Module
print("Square Root:", math.sqrt(36))

# Random Module
print("Random Number:", random.randint(1, 10))

# Date and Time Module
today = datetime.date.today()
print("Today's Date:", today)

# Package Example
from collections import Counter

fruits = ["Apple", "Banana", "Apple", "Mango", "Banana", "Apple"]

count = Counter(fruits)

print("Fruit Count:", count)
# Python Regular Expressions

import re

text = "My name is Vaishnavi and my age is 20"

# Find digits
numbers = re.findall(r"\d+", text)
print("Numbers:", numbers)

# Find words
words = re.findall(r"[A-Za-z]+", text)
print("Words:", words)

# Search a word
result = re.search("Vaishnavi", text)

if result:
    print("Name found!")

# Replace text
new_text = re.sub("Vaishnavi", "Student", text)
print(new_text)
# Python JSON Handling

import json

# Python Dictionary
student = {
    "name": "Vaishnavi",
    "age": 20,
    "course": "Python"
}

# Convert Dictionary into JSON
json_data = json.dumps(student)
print("JSON Data:", json_data)

# Convert JSON into Dictionary
new_data = json.loads(json_data)
print("Student Name:", new_data["name"])
print("Student Age:", new_data["age"])

# Display JSON in readable format
print(json.dumps(student, indent=4))
# Python SQLite Database

import sqlite3

# Connect to database
connection = sqlite3.connect("student.db")

# Create cursor
cursor = connection.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER
)
""")

# Insert data
cursor.execute(
    "INSERT INTO students (name, age) VALUES (?, ?)",
    ("Vaishnavi", 20)
)

# Display data
cursor.execute("SELECT * FROM students")

students = cursor.fetchall()

for student in students:
    print(student)

# Save and close
connection.commit()
connection.close()
# Python API Requests

import urllib.request
import json

url = "https://jsonplaceholder.typicode.com/users/1"

try:
    with urllib.request.urlopen(url) as response:
        data = json.loads(response.read().decode())

    print("User Name:", data["name"])
    print("Email:", data["email"])
    print("City:", data["address"]["city"])

except Exception as error:
    print("Error:", error)
# Python Virtual Environment and PIP

import sys

# Python Version
print("Python Version:")
print(sys.version)

# Python Executable Path
print("Python Path:")
print(sys.executable)

# Installed Python Packages
import subprocess

result = subprocess.run(
    [sys.executable, "-m", "pip", "--version"],
    capture_output=True,
    text=True
)

print("PIP Version:")
print(result.stdout)
# Python Unit Testing

import unittest

def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

class TestCalculator(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(add(10, 20), 30)

    def test_multiplication(self):
        self.assertEqual(multiply(5, 4), 20)

    def test_zero(self):
        self.assertEqual(add(0, 5), 5)

if __name__ == "__main__":
    unittest.main()
# Python NumPy Basics

import numpy as np

# Create an array
numbers = np.array([10, 20, 30, 40, 50])

print("Array:", numbers)

# Addition
print("Addition:", numbers + 5)

# Multiplication
print("Multiplication:", numbers * 2)

# Find sum
print("Sum:", np.sum(numbers))

# Find average
print("Average:", np.mean(numbers))

# Find maximum and minimum
print("Maximum:", np.max(numbers))
print("Minimum:", np.min(numbers))
