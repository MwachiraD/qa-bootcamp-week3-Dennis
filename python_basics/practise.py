# This is a simple comment in Python

x,y ,name , is_cool = 10, 20, "John", True

a = x + y

print(a)
print(type(a))

name = "Alice"
age = 30

print("My name is " + name + " and I am " + str(age) + " years old.")
print(f"My name is {name} and I am {age} years old.")


numbers = [1, 2, 3, 4, 5]
fruits = ["apple", "banana", "cherry"]

print(numbers[0])  # Output: 1
print(fruits[1])   # Output: banana

fruits.append("orange")
print(fruits)  # Output: ['apple', 'banana', 'cherry', 'orange']

fruits_set = set(fruits)
print(fruits_set)  # Output: {'banana', 'cherry', 'orange', 'apple'}
fruits_set.add("kiwi")
print(fruits_set)  # Output: {'banana', 'cherry', 'kiwi', 'orange', 'apple'}
fruits_set.remove("banana")
print(fruits_set)  # Output: {'cherry', 'kiwi', 'orange



fruits_dict = {"apple": 1, "banana": 2, "cherry": 3}
print(fruits_dict["banana"])  # Output: 2



def say_hello(name):
    print(f"Hello, {name}!")

say_hello("Alice")  # Output: Hello, Alice!

def getSum(a, b):
    return a + b



numbers = [1, 2, 3, 4, 5]
if x in numbers:
    print(f"{x} is in the list.")



class User:
    def __init__(self, name, email, age):
        self.name = name
        self.email = email
        self.age = age

    def greet(self):
        print(f"Hello, my name is {self.name} and I am {self.age} years old.")
    def has_birthday(self):
        self.age += 1
        print(f"Happy Birthday! I am now {self.age} years old.")
brad = User("Brad Traversy", "brad@example.com", 30)
brad.greet()
brad.has_birthday()
