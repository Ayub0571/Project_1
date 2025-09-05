# class Human:
#     def __init__(self, name, age, sex, work_place):
#         self.name = name
#         self.age = age
#         self.sex = sex
#         self.workplase = work_place
#     def get_info(self):
#         print(self.name, self.age, self.sex, self.workplase)
# member = Human('John', 23,'Male','Doctor')
# member.get_info()



# class Bankaccaunt:
#     def __init__(self, balance):
#         self._balance = balance
#     def deposid(self, amount):
#         self._balance += amount
#     def get_balance(self):
#         return self._balance
#
# account = Bankaccaunt(1000)
# account.deposid(500)
# print(account.get_balance())

# class Animal:
#     def making_sound(self):
#         print('Some sounds')
# class Dog(Animal):
#     def making_sound(self):
#         print('Gaf-Gaf')
# class Cat(Animal):
#     def making_sound(self):
#         print('May-may')
# dog = Dog()
# cat = Cat()
# dog.making_sound()
# cat.making_sound()

# class Person:
#     def sound(self):
#         print('Hey, you')
# class Dog:
#     def sound(self):
#         print('Gaf')
# class Cat:
#     def sound(self):
#         print('May')
# animals = [Person(), Dog(), Cat()]
# for i in animals:
#     i.sound()

# class Car:
#     def __init__(self, brand, model, year):
#         self.brand = brand
#         self.model = model
#         self.year = year
#     def get_info(self):
#         print(f'Car: {self.brand}, ' f'Model: {self.model}, ' f'Year: {self.year}')
# car = Car('Toyota', 'Brand', 2010)
# car.get_info()

# class BankAccount:
#     def __init__(self, balance):
#         self._balance = balance
#
#     def withdraw(self, amount):
#         if amount > self._balance:
#             print('Not enogh money')
#         else:
#             self._balance -= amount
#
#     def get_money(self):
#         return self._balance
# money = BankAccount(1000)
# money.withdraw(500)
# print(money.get_money())

# class Employee:
#     def __init__(self, earn_money):
#         self.earn_money = earn_money
#     def get_info(self):
#         return f'Salary: {self.earn_money}'
#
# class Developer(Employee):
#     def __init__(self, work, earn_money):
#         super().__init__(earn_money)
#         self.work = work
#
#     def get_info(self):
#         return f"Разработчик ({self.work}), {super().get_info()}"
#
# class Manager(Employee):
#     def __init__(self, work, earn_money):
#         super().__init__(earn_money)
#         self.work = work
#
#     def get_info(self):
#         return f"Менеджер ({self.work}), {super().get_info()}"
#
# developer = Developer('Developer', 20000)
# manager = Manager('Manager', 30000)
# print(developer.get_info())
# print(manager.get_info())

# class Animals:
#     def __init__(self):
#         pass
#     def move(self):
#         print('Some sounds!!')
# class Dog(Animals):
#     def move(self):
#         print('Gaf-Gaf')
# class Cat(Animals):
#     def move(self):
#         print('May-may')
# animals = [Cat(), Dog()]
# for i in animals:
#     i.move()

# class Employ:
#     def __init__(self, earning_money):
#         self._earning_money = earning_money
#     def get_info(self):
#         return f"Some is:, {self._earning_money}"
# class Developer(Employ):
#     def __init__(self, _erning_money, work):
#         super().__init__(_erning_money)
#         self._work = work
#     def get_info(self):
#         return f'Work is {self._work}, {super().get_info()}'
# class Manager(Employ):
#     def __init__(self, _earning_money, work):
#         super().__init__(_earning_money)
#         self._work = work
#     def get_info(self):
#         return f'Work is {self._work}, {super().get_info()}'
# devel = Developer(120000, 'Developer')
# manager = Manager(200000, 'Manager')
# print(devel.get_info())
# print(manager.get_info())

# class Workers:
#     def __init__(self, making_money):
#         self.__making_money = making_money
#     def get_info(self):
#         return f'Salary is {self.__making_money}'
# class Doveloper(Workers):
#     def __init__(self, work, sex, __making_money):
#         super().__init__(__making_money)
#         self.__work = work
#         self.__sex = sex
#     def get_info(self):
#         return f'Work is {self.__work}, {super().get_info()}, Sex is {self.__sex}'
# class Manager(Workers):
#     def __init__(self, work, sex, __making_money):
#         super().__init__(__making_money)
#         self.__work = work
#         self.__sex = sex
#     def get_info(self):
#         return f'Work is {self.__work}, {super().get_info()}, Sex is {self.__sex}'
#
# develep = Doveloper('Doveloper', 'Male', 120000)
# manager = Manager('Manager', 'Female', 230000)
# print(develep.get_info())
# print(manager.get_info())

# class Animal:
#     def __init__(self, name):
#         self.name = name
# class Dog(Animal):
#     def make_sound(self):
#         return f'{self.name}: Wouw!'
# class Cat(Animal):
#     def make_sound(self):
#         return f'{self.name}: Meow!'
# dog = Dog('Jate')
# cat = Cat('Kate')
# print(dog.make_sound())
# print(cat.make_sound())

# class Transport:
#     def move(self):
#         print('Moving')
# class Car(Transport):
#     def move(self):
#         super().move()
#         print("Driving")
# class Bicycle(Transport):
#     def move(self):
#         super().move()
#         print("Pedaling")
# transports = [Car(), Bicycle()]
# for i in transports:
#     i.move()



class BankAccount:
    def __init__(self, balance):
        self._balance = balance  # Инкапсуляция

    def deposit(self, amount):
        if amount <= 0:
            print("Ошибка: нельзя внести отрицательную сумму!")
        else:
            self._balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            print("Ошибка: нельзя снять отрицательную сумму!")
        elif self._balance < amount:
            print("Ошибка: недостаточно денег!")
        else:
            self._balance -= amount

    def get_balance(self):
        return self._balance  # Возвращает баланс

account = BankAccount(1000)
account.deposit(500)
account.withdraw(300)
print(account.get_balance())

# class Bank:
#     def __init__(self, balance):
#         self._balance = balance
#     def deposit(self, amount):
#         if amount <= 0:
#             print('less than -1')
#         else:
#             self._balance += amount
#     def withdraw(self, amount):
#         if amount <= 0:
#             print('Less than -2')
#         elif self._balance < 0:
#             print('Not enogh money')
#         else:
#             self._balance -= amount
#     def get_result(self):
#         return self._balance
# account = Bank(100)
# account.deposit(-200)
# account.withdraw(-150)
# print(account.get_result())


# class Person:
#     def __init__(self, name, age):
#         self._name = name
#         self._age = age
#     def get_info(self):
#         return f'{self._name} {self._age}'
#
# class Student(Person):
#     def __init__(self, name, age, grade):
#         super().__init__(name,age)
#         self._grade = grade
#     def get_info(self):
#         return f'{self._name} {self._age} {self._grade}'
# class Teacher(Person):
#     def __init__(self, name, age, subject):
#         super().__init__(name, age)
#         self._subject = subject
#     def get_info(self):
#         return f'{self._name} {self._age} {self._subject}'
#
# people = [Person('Alex', 23), Student('Kate', 20, 5), Teacher('John',48,'Math')]
# for i in people:
#     print(i.get_info())

