# class Person:
#     def __init__(self, age):
#         self.__age = age
#
#     def set_age(self, age):
#         if age >= 0 and age <= 100:
#             self.__age = age
#         else:
#             print("Возвраст не может быть отрицательным, либо превышать реальные цифры")
#
#     def get_age(self):
#         return self.__age
#
# p = Person(0)
# p.set_age(32)
# print(p.get_age())


# class Animal:
#     def __init__(self, name):
#         self.name = name
#     def speak(self):
#         return "I am an animal"
#
# class Dog(Animal):
#     def speak(self):
#         return "Woof"
#
# class Cat(Animal):
#     def speak(self):
#         return "Meow"
#
# dog = Dog("Buddy")
# cat = Cat("Kitty")
#
# print(dog.name, dog.speak())
# print(cat.name, cat.speak())


# class Vehicle:
#     def move(self):
#         return "Vehicle is moving"
#
# class Car(Vehicle):
#     def move(self):
#         return "Car is moving"
#
# class Bicycle(Vehicle):
#     def move(self):
#         return "Bicycle is moving"
#
# car = Car()
# bike = Bicycle()
#
# print(car.move())
# print(bike.move())


from abc import ABC, abstractmethod
import math

class Shape:
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def area(self):
        return self.width * self.height

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return math.pi * (self.radius ** 2)

rect = Rectangle(10, 5)
circle = Circle(7)

print(rect.area())  # Вывод: 50
print(circle.area())  # Вывод: ~153.94
