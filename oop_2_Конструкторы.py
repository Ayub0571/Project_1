#Конструкторы
#__init__ конструктор
from pkgutil import get_data


# class Cat:
#     name = None
#     age = None
#     isHappy = None
#
#     def __init__(self, name = None, age = None, isHappy = None):
#         self.name = name
#         self.age = age
#         self.isHappy = isHappy
#         self.get_data()
#
#
#     def set_data(self, name=None, age = None, isHappy = None):
#         self.name = name
#         self.age = age
#         self.isHappy = isHappy
#
#     def get_data(self):
#         print(self.name, 'age:', self.age, '. Happy:', self.isHappy)
#
#
# cat_1 = Cat()
# cat_1.get_data()
# # cat_1.set_data('Barsic', 3, True)
#
#
# cat_2 = Cat('Jolen',2,False)
# # cat_2.set_data('Jolen',2,False)

# class Car:
#     def __init__(self, name, brand):
#         self.name = name
#         self.brand = brand
#     def info(self):
#         return f'Car: {self.name} brand is {self.brand}'
# car = Car('Porter', 'Hunday')
# print(car.info())

# class Dog:
#     def __init__(self, name):
#         self.name = name
#     def bark(self):
#         return f'{self.name} is barking'
# dog_1 = Dog('Kate')
# print(dog_1.bark())

# class Animal:
#     def making_sound(self):
#         return None
# class Cat(Animal):
#     def making_sound(self):
#         return 'May-may'
# class Dog(Animal):
#     def making_sound(self):
#         return 'Gav-gav'
# cat = Cat()
# dog = Dog()
# animal = Animal()
# print(cat.making_sound())
# print(dog.making_sound())
# print(animal.making_sound())

# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     def greet(self):
#         return f'Your name is {self.name}, age is {self.age}'
#
# class Student(Person):
#     def __init__(self, name, age, grade):
#         super().__init__(name, age)  # Вызываем конструктор родительского класса
#         self.grade = grade  # Исправили опечатку (было self.grage)
#
#     def greeting(self):  # Исправили опечатку в названии метода
#         return f'My name is {self.name}, my grade is {self.grade}'
#
# # Создаем объекты
# per = Person('Jonny', 20)
# st = Student('Alex', 16)
#
# print(per.greet())    # Your name is Jonny, age is 20
# print(st.greeting())  # My name is Alex, my grade is 5

# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#     def greet(self):
#         return f'Hi my name is {self.name} I am {self.age}'
# class Student(Person):
#     def __init__(self, name, age, grade):
#         super().__init__(name,age)
#         self.grade = grade
#     def greeting(self):
#         return f'My name {self.name} I am {self.age} my grade is {self.grade}'
# per = Person('John',23)
# st = Student('Kate', 16,5)
# print(per.greet())
# print(st.greeting())

# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#     def greet(self):
#         print(f'My name is {self.name} I am {self.age} years old')
# per = Person('Kate', 456)
# per.greet()


# class Animal:
#     def making_sound(self):
#         return None
# class Cat(Animal):
#     def making_sound(self):
#         return 'May'
# class Dog(Animal):
#     def making_sound(self):
#         return 'Gaf'
#
# animals = [Animal(), Cat(), Dog()]
# for i in animals:
#     print(i.making_sound())

class Vehicle:
   def __init__(self, brand, model):
       self.brand = brand
       self.model = model
   def info(self):
        return f'{self.brand} - {self.model}'

class Car(Vehicle):
    def __init__(self, brand, model, seats):
        super().__init__(brand, model)
        self.seats = seats
    def info(self):
        return f'{super().info()} - {self.seats}'

class Bike(Vehicle):
    def __init__(self, brand, model, bike_type):
        super().__init__(brand, model)
        self.bike_type = bike_type
    def info(self):
        return f'{super().info()} - {self.bike_type}'

class Track(Vehicle):
    def __init__(self, brand, model, seats):
        super().__init__(brand, model)
        self.__seats = seats

    def info(self):
        return self.__seats

    def get_seat(self, seats):
        if seats > 0:
            self.__seats = seats
        else:
            print('No seats')

    def get_info(self):
        return f'{super().info()} - {self.__seats}'

class Employee:
    def __init__(self, name, salary, give_raise):
        self.__name = name
        self.__salary = salary

    def get_name(self):
        return self.__name

    def get_salary(self):
        return self.__salary

    def get_role(self):
        return "Employee"

    def give_money(self, amount):
        if amount > 0:
            self.__salary += amount
        else:
            print('Must not be lower than 0')

    def __str__(self):
        return f'{self.get_name()} - {self.get_salary()} - {self.get_role()}'


class Manager(Employee):
    def get_role(self):
        return "Manager"


class Developer(Employee):
    def get_role(self):
        return "Developer"

man = Manager('d', 12, 12)
print(man)