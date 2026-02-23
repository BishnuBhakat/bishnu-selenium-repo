# print("hello")
# c=6
# a="hello"
# print(c)
# print(a)
# c,b,d=6,7.9,"helo"
# print(c,b,d)
# print("Value is :",c)
# print(type(c))
# s="       hello:World          "
# print(s.split(":"))
# print(s.replace(" ",""))
# print(s.strip())
# age=21
# print("My age is :",age)
# print(age,"My age is:")
# print(f"My age is {age} years old")
# s="hello"
# s1=s.upper()
# print(s1)
# # print(s)
# x = 15
# y = 4

# print(x + y)
# print(x - y)
# print(x * y)
# print(x / y)
# print(x % y)
# print(x ** y)
# # print(x // y)
# x=9
# x&=3
# print(x)
# x = ["apple", "banana"]
# y = ["apple", "banana"]
# z = x
#
# print(x is z)
# print(x is y)
# print(x == y)
# if 3>4 :
#     pass
# else:
# #     pass
# month =4
# day = 4
# match day:
#   case 1 | 2 | 3 | 4 | 5 if month == 4:
#     print("A weekday in April")
#   case 1 | 2 | 3 | 4 | 5 if month == 5:
#     print("A weekday in May")
#   case _:
#     print("No match")
# if 3<4:
#   print("A weekday in June")
# a=2
# if a>2:
#   print("greater")
# elif a<2:
#   print("smaller")
# else:
#   print("equal")
#ternary or shorthand if/else
# a=5
# print("greater") if a>2 else print("not greater")

# file=open("test.txt")
# print(file.read(),end="")
# print(file.readline())
# print(file.readlines())
# line =file.readline()
# while line !="":
#   print(line,end="")
#   line=file.readline()
# file.close()
# def my_function(*kids):
# #   print("The youngest child is " + kids[2])
# my_function("Emil", "Tobias", "Linus")
# def my_function(*args):
#   print("Type:", type(args))
#   print("First argument:", args[0])
#   print("Second argument:", args[1])
#   print("All arguments:", args)
#
# my_function("Emil", 5, "Linus")
# class Person:
#   def __init__(self, name, age):
#     self.name = name
#     self.age = age
#
# p1 = Person("Emil", 36)
# print(p1)
# class Person:
#   def __init__(self, name, age):
#     self.name = name
#     self.age = age
#
#   def __str__(self):
#     return f"{self.name} ({self.age})"
#
# p1 = Person("Tobias", 36)
# print(p1)
# class Car:
#   def __init__(self, brand, model):
#     self.brand = brand
#     self.model = model
#
#   def move(self):
#     print("Drive!")
#
# class Boat:
#   def __init__(self, brand, model):
#     self.brand = brand
#     self.model = model
#
#   def move(self):
#     print("Sail!")
#
# class Plane:
#   def __init__(self, brand, model):
#     self.brand = brand
#     self.model = model
#
#   def move(self):
#     print("Fly!")
#
# car1 = Car("Ford", "Mustang")       #Create a Car object
# boat1 = Boat("Ibiza", "Touring 20") #Create a Boat object
# plane1 = Plane("Boeing", "747")     #Create a Plane object
#
# for x in (car1, boat1, plane1):
#   x.move()
class Vehicle:
  def __init__(self, brand, model):
    self.brand = brand
    self.model = model

  def move(self):
    print("Move!")

class Car(Vehicle):
  pass

class Boat(Vehicle):
  def move(self):
    print("Sail!")

class Plane(Vehicle):
  def move(self):
    print("Fly!")

car1 = Car("Ford", "Mustang")       #Create a Car object
boat1 = Boat("Ibiza", "Touring 20") #Create a Boat object
plane1 = Plane("Boeing", "747")     #Create a Plane object

for x in (car1, boat1, plane1):
  print(x.brand)
  print(x.model)
  x.move()