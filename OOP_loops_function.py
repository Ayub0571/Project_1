# class Human():
#     def __init__(self, name, age, sex):
#         self.name = name
#         self.age = age
#         self.sex = sex
#     def get_info(self):
#         return f'Name: {self.name} Age: {self.age} Sex: {self.sex}'
# human = Human('Alex', 23, 'Male')
# print(human.get_info())
from multiprocessing.pool import worker
from xml.sax.saxutils import escape


# class Animals():
#     def making_sounds(self):
#         print('Some sounds!')
# class Cat(Animals):
#     def making_sounds(self):
#         print('May-may')
# class Dog(Animals):
#     def making_sounds(self):
#         print('Gaf-Gaf')
# dog = Dog()
# cat = Cat()
# animals = Animals()
# dog.making_sounds()
# cat.making_sounds()
# animals.making_sounds()

# class Worker:
#     def __init__(self, name, age, sex):
#         self._name = name
#         self._age = age
#         self._sex = sex
#
#     def info(self):
#         return f'{self._name} {self._age} {self._sex}'
#
#
# class Developer(Worker):
#     def __init__(self, name, age, sex, workplace):
#         super().__init__(name, age, sex)
#         self._workplace = workplace
#
#     def info(self):
#         return f'{super().info()} {self._workplace}'
#
#
# class Manager(Worker):
#     def __init__(self, name, age, sex, workplace, responsibilities):
#         super().__init__(name, age, sex)
#         self._workplace = workplace
#         self._responsibilities = responsibilities
#
#     def info(self):
#         return f'{super().info()} {self._workplace} {self._responsibilities}'
#
#
# worker = Worker('Sean', 18, 'Male')
# developer = Developer('Kate', 40, 'Female', 'Office')
# manager = Manager('John', 50, 'Male', 'Office', 'Management')
#
# print(worker.info())
# print(developer.info())
# print(manager.info())
# from datetime import datetime
#
# class Car:
#     def __init__(self, brand, model, year):
#         self._brand = brand
#         self._model = model
#         self._year = year  # Сделал приватным (по аналогии с другими атрибутами)
#
#     def display_info(self):
#         return f'{self._brand} {self._model} ({self._year})'
#
#     def age(self):
#         current_year = datetime.now().year
#         return current_year - self._year
#
#
# class ElectricCar(Car):
#     def __init__(self, brand, model, year, battery_capacity):
#         super().__init__(brand, model, year)
#         self._battery_capacity = battery_capacity
#
#     def battery_info(self):
#         return f'Battery: {self._battery_capacity} kWh'  # Добавил единицы измерения
#
#     def display_info(self):
#         return f'{super().display_info()} | {self.battery_info()}'
#
#
# # Тестирование
# car = Car("Toyota", "Camry", 2000)
# elect = ElectricCar("Tesla", "Model S", 2022, 100)
#
# print(car.display_info())  # Toyota Camry (2000)
# print(f'Возраст машины: {car.age()} лет')
#
# print(elect.display_info())  # Tesla Model S (2022) | Battery: 100 kWh
# print(f'Возраст электромобиля: {elect.age()} лет')

# class Car:
#     def __init__(self, brand, model, year):
#         self.__brand = brand
#         self.__model = model
#         self.__year = year
#     def display_info(self):
#         return f'Car: {self.__brand} Model: {self.__model} Year: {self.__year}'

# car_1 = [
#     Car("Toyota", "Camry", 2020),
#     Car("Porter", "Audi", 2021),
#     Car("Audi", "Deo", 2010)
# ]
#
# cars = []
# while True:
#     brand = input('Enter: ')
#     if brand.lower() == 'stop':
#         break
#     model = input('Enter: ')
#     year = input('Enter: ')
#     if not year.isdigit():
#         print ("Ошибка: год должен быть числом! Попробуйте снова.")
#         continue
#     cars.append(Car(brand, model, int(year)))
# print("\n=== Список введенных машин ===")
# for i in cars:
#     print(i.display_info())

# class Car:
#     def __init__(self, make, model, year, color):
#         self.make = make
#         self.model = model
#         self.year = year
#         self.color = color
#
#     def __str__(self):
#         return f"{self.color} {self.make} {self.model} ({self.year})"
#
# def create_car():
#     """
#     Запрашивает данные у пользователя и возвращает объект Car.
#     """
#
#     make = input("Введите марку автомобиля: ")
#     model = input("Введите модель автомобиля: ")
#
#     while True:  # Проверяем, что год введен правильно
#         year = input("Введите год выпуска автомобиля: ")
#         if year.isdigit():
#             year = int(year)
#             break
#         print("Ошибка: год должен быть числом!")
#
#     color = input("Введите цвет автомобиля: ")
#
#     return Car(make, model, year, color)
#
# # Пример использования
# my_car = create_car()
# print("\nВы создали машину:")
# print(my_car)

# class Car:
#     def __init__(self, make, model, year):
#         self.make = make
#         self.model = model
#         self.year = year
#     def __str__(self):
#         return f"{self.make} {self.model} ({self.year})"
#
# car = Car("Toyota", "Camry", 2020)
# print(car)

# class Person:
#     def __init__(self, name, age, city):
#         self.__name = name
#         self.__age = age
#         self.__city = city
#
#     def __str__(self):
#         return f'Имя: {self.__name} | Возраст: {self.__age} | Город: {self.__city}'
#
#     def is_adult(self):
#         return self.__age >= 18
#
# person1 = Person("Иван", 25, "Москва")
# person2 = Person("Анна", 30, "Санкт-Петербург")
# person3 = Person("Максим", 22, "Новосибирск")
# people_1 = [person1, person2, person3]
# for i in people_1:
#     status = "Совершеннолетний" if i.is_adult() else "Несовершеннолетний"
#     print(f'{i} | {status}')

# class Product:
#     def __init__(self, name, price, quantity ):
#         self.__name = name
#         self.__price = price
#         self.__quantity = quantity
#     def total_price(self):
#         return self.__price * self.__quantity
#     def __str__(self):
#         return f'Product: {self.__name} | Price: {self.__price} | Quantity: {self.__quantity} | Total price: {self.total_price()}'
#
# food = Product('Apple', 30, 5)
# food_2 = Product('Cheze', 100, 2)
# food_3 = Product('Bread', 20, 5)
# products = [food, food_2, food_3]
# for i in products:
#     print(i)

# class Book:
#     def __init__(self, title, author, year):
#         self.__title = title
#         self.__author = author
#         self.__year = year
#
#     def __str__(self):
#         return f'{self.__title} | {self.__author} | {self.__year}'
#
# class Library:
#     def __init__(self):
#         self.__books = []
#     def add_book(self, book):
#         self.__books.append(book)
#     def display_books(self):
#         if not self.__books:
#             print("В библиотеке пока нет книг.")
#         else:
#             print("\n📚 Книги в библиотеке:")
#             for book in self.__books:
#                 print(book)
#
#     def find_book(self, title):
#         """ Ищет книгу по названию """
#         for book in self.books:
#             if book.title.lower() == title.lower():  # Сравниваем без учета регистра
#                 return book
#         return "Книга не найдена"
#
# book1 = Book("1984", "Джордж Оруэлл", 1949)
# book2 = Book("Мастер и Маргарита", "Михаил Булгаков", 1967)
# book3 = Book("Преступление и наказание", "Фёдор Достоевский", 1866)
# library = Library()
# library.add_book(book1)
# library.add_book(book2)
# library.add_book(book3)
# library.display_books()
# library.find_book('1984')

# class Student:
#     def __init__(self, name, age, grades):
#         self.__name = name
#         self.__age = age
#         self.__grades = grades
#
#     def __str__(self):
#         return f'{self.__name} | {self.__age} | {self.__grades}'
#
#     def average_grade(self):
#         avg = sum(self.__grades) / len(self.__grades)
#         return f'Middle grades: {avg:.2f}'
#
# students = Student("Иван", 20, [5, 4, 3, 5, 5])
# print(students.average_grade())
from datetime import datetime
# class Car:
#     def __init__(self, brand, model, year):
#         self.__brand = brand
#         self.__model = model
#         self.__year = year
#     def __str__(self):
#         return f'{self.__brand} {self.__model} {self.__year}'
#
#     def age(self):
#         corrent = datetime.now().year
#         return corrent - self.__year
# car = Car('Honda', 'Hynday', 2000)
# car_2 = Car('Audi', 'Hynday', 2020)
# car_3 = Car('Kamry', 'Hynday', 2010)
# cars = [car, car_2, car_3]
# for i in cars:
#     print(i.age())

# class Book:
#     def __init__(self, title, author, year):
#         self.__title = title
#         self.__author = author
#         self.__year = year
#
#     def __str__(self):
#         return f'{self.__title} | {self.__author} | {self.__year}'
#
# class Library:
#     def __init__(self):
#         self.__books = []
#     def add_book(self, book):
#         self.__books.append(book)
#     def display_books(self):
#         if not self.__books:
#             print("В библиотеке пока нет книг.")
#         else:
#             print("\n📚 Книги в библиотеке:")
#             for book in self.__books:
#                 print(book)
#
#
# book1 = Book("1984", "Джордж Оруэлл", 1949)
# book2 = Book("Мастер и Маргарита", "Михаил Булгаков", 1967)
# book3 = Book("Преступление и наказание", "Фёдор Достоевский", 1866)
# library = Library()
# library.add_book(book1)
# library.add_book(book2)
# library.add_book(book3)
# library.display_books()

# class Person:
#     def __init__(self, name, age):
#         self.__name = name
#         self.__age = age
#
#     def introduce(self):
#         return f'{self.__name} | {self.__age}'
# pers = Person("John", 23)
# pers_1 = Person("Kate", 18)
# pers_2 = Person("Robert", 40)
# per_3 = Person("Ivan", 13)
# pers_4 = Person("Amma", 23)
# genrel = [pers, pers_1, pers_2, per_3, pers_4]
# for i in genrel:
#     print(i.introduce())
#
# class Calculator:
#     def __init__(self):
#         self.a = int(input('Enter: '))
#         self.b = int(input('Enter: '))
#     def add(self):
#         return self.a + self.b
#     def subtract(self):
#         return self.a - self.b
#     def multiplay(self):
#         return self.a * self.b
#     def divide(self):
#         if self.b == 0:
#             return 'Error. You cannot divide to 0'
#         return self.a / self.b
# cal = Calculator()
# print(cal.divide())
#
# class Student:
#     def __init__(self, name, grades):
#         self.__name = name
#         self.__grades = grades
#     def __str__(self):
#         return f'{self.__name} | {self.__grades}'
#
#     def average_grade(self):
#         ave = sum(self.__grades) / len(self.__grades)
#         return f'{ave: .2f}'
# student = Student('John', [5,1,2,3,4])
# student_2 = Student('Kate', [5,3,8,9])
# student_3 = Student('Amma', [1,5,2,7])
# student_4 = Student('Karl', [6,1,9,4])
# students = [student, student_2, student_3, student_4]
# for i in students:
#     print(i.average_grade())
#
# class Product:
#     def __init__(self, name, price):
#         self.__name = name
#         self.__price = price
#     def __str__(self):
#         return f'{self.__name} | {self.__price}'
#     def check_price(self):
#         if self.__price > 100:
#             return self
#         else:
#             return None
# food = Product('Cheze', 100)
# food_2 = Product('Candy', 70)
# food_3 = Product('Bread', 90)
# food_4 = Product('Meat', 500)
# food_5 = Product('Butter', 120)
# food_6 = Product('Water', 60)
# foods = [food, food_2, food_3,food_4, food_5, food_6]
# for i in foods:
#     result = i.check_price()
#     if result is not None:
#         print(result)

# class Person:
#     def __init__(self, name, age):
#         self.name = name  # убрал "__" для удобства
#         self.age = age
#
#     def introduce(self):
#         return f'{self.name} | {self.age}'
#
# people = [
#     Person("John", 23),
#     Person("Kate", 18),
#     Person("Robert", 40),
#     Person("Ivan", 13),
#     Person("Amma", 23)
# ]
#
# for person in people:
#     print(person.introduce())
#
# class Calculator:
#     def __init__(self, a, b):
#         self.a = a
#         self.b = b
#
#     def add(self):
#         return self.a + self.b
#
#     def subtract(self):
#         return self.a - self.b
#
#     def multiply(self):  # исправил название
#         return self.a * self.b
#
#     def divide(self):
#         return 'Error. You cannot divide by 0' if self.b == 0 else self.a / self.b
#
# # Функция для запроса ввода
# def get_numbers():
#     a = int(input('Enter first number: '))
#     b = int(input('Enter second number: '))
#     return a, b
#
# a, b = get_numbers()
# calc = Calculator(a, b)
# print(calc.divide())
#
# class Student:
#     def __init__(self, name, grades):
#         self.name = name
#         self.grades = grades
#
#     def __str__(self):
#         return f'{self.name} | {self.grades}'
#
#     def average_grade(self):
#         return f'{sum(self.grades) / len(self.grades):.2f}'
#
# students = [
#     Student('John', [5, 1, 2, 3, 4]),
#     Student('Kate', [5, 3, 8, 9]),
#     Student('Amma', [1, 5, 2, 7]),
#     Student('Karl', [6, 1, 9, 4])
# ]
#
# for student in students:
#     print(student.average_grade())
#
# class Product:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
#
#     def __str__(self):
#         return f'{self.name} | {self.price}'
#
# products = [
#     Product('Cheese', 100),
#     Product('Candy', 70),
#     Product('Bread', 90),
#     Product('Meat', 500),
#     Product('Butter', 120),
#     Product('Water', 60)
# ]
#
# # Фильтр дорогих товаров
# expensive_products = [p for p in products if p.price > 100]
#
# for product in expensive_products:
#     print(product)

# class Task:
#     def __init__(self, title):
#         self.title = title
#         self.status = False  # По умолчанию задача не выполнена
#
#     def complete(self):
#         self.status = True  # Отмечаем задачу как выполненную
#
# # Создаем задачу
# task1 = Task("Сделать домашку")
#
# # Проверяем, какая у нее информация
# print(task1.title)  # Выведет: Сделать домашку
# print(task1.status)  # Выведет: False
#
# # Выполняем задачу
# task1.complete()
#
# # Проверяем статус снова
# print(task1.status)  # Выведет: True

