# def example(*args, **kwargs):
#     print('*args', args)
#     print('**kwargs', kwargs)
# example(1,2,3, name = 'Alice', age=23)

# def methods(func):
#     def wrapper(self, *args, **kwargs):
#         print(f'Method: {func.__name__} with arguments: {args} and {kwargs}')
#         return func(self, *args, **kwargs)
#     return wrapper
#
# class Calculator:
#     def __init__(self, value=0):
#         self._value = value
#
#     @methods
#     def add(self, num):
#         self._value += num
#         return self._value
#
#     @methods
#     def subtract(self, num):
#         self._value -= num
#         return self._value
#
#     @methods
#     def mult(self, num):
#         self._value *= num
#         return self._value
#
#     @methods
#     def divide(self, num):
#         if num == 0:
#             print("Ошибка: деление на ноль!")
#             return self._value
#         self._value /= num
#         return self._value
#
# # Тестируем
# calc = Calculator()
# print(calc.add(10))       # 10
# print(calc.subtract(3))   # 7
# print(calc.mult(5))       # 35
# print(calc.divide(7))     # 5.0
# print(calc.divide(0))     # Ошибка: деление на ноль!

# def log(func):
#     def wrapper(*args, **kwargs):
#         print(f'Funcion: {func.__name__} arguments: {args} with: {kwargs}')
#         result = func(*args, **kwargs)
#         print(f'Function@: {func.__name__} and Result: {result}')
#         return result
#     return wrapper
#
# @log
# def add(a,b):
#     return a + b
# add(3,4)
# add(a=3, b=3)


# def exmaple(func):
#     @functools.wraps(func)
#     def wrapper(*args, **kwargs):
#         result = func(*args, **kwargs) / 5
#         res = result * 10
#         return res
#     return wrapper
#
# @exmaple
# def num(a,b):
#     return a + b
# print(num(5,5))
# print(num.__name__)

# import functools
#
# def logging(func):
#     @functools.wraps(func)
#     def wrapped(self, *args, **kwargs):
#         print(f'Вывод: Method: {func.__name__} with arguments: {args} and {kwargs}')
#         result = func(self, *args, **kwargs)
#         if func.__name__ in ["deposit", "withdraw"]:
#             print(f'Текущий баланс: {self._balance}')
#         return result
#     return wrapped
#
# class BankAccount:
#     def __init__(self, balance):
#         self._balance = balance
#
#     @logging
#     def deposit(self, amount):
#         if amount <= 0:
#             print('Error!!')
#         else:
#             self._balance += amount
#
#     @logging
#     def withdraw(self, amount):
#         if amount <= 0:
#             print('Error_2!!!')
#         elif self._balance < amount:
#             print('Less money!!')
#         else:
#             self._balance -= amount
#
#
#     def get_balance(self):
#         return self._balance
#
# # Тестируем
# money = BankAccount(100)
# money.deposit(50)     # Выводит операцию и текущий баланс
# money.withdraw(30)    # Выводит операцию и текущий баланс
# print(money.get_balance())  # Просто возвращает текущий баланс


# import functools
# # Декоратор для проверки роли
# def access_control(req_role):
#     def decorator(func):
#         @functools.wraps(func)
#         def wrapper(self, *args, **kwargs):
#             if self._role != req_role:
#                 print(f'Error! You need: {req_role} role')
#                 return
#             print(f'Access granted: {self._role}')
#             return func(self, *args, **kwargs)
#         return wrapper
#     return decorator
#
# class User:
#     def __init__(self, username, role):
#         self._username = username
#         self._role = role  # правильно используем _role
#
#     @access_control('admin')
#     def access_admin(self):
#         print(f'Welcome: {self._username}, Admin')
#
#     @access_control('user')
#     def view_user(self):
#         print(f'Welcome: {self._username}, User')
#
# # Создаём пользователей
# user_1 = User('Bob', 'admin')
# user_1.access_admin()  # Доступ для администратора
# user_1.view_user()  # Ошибка: у него роль admin
#
# user_2 = User('Kate', 'user')
# user_2.access_admin()  # Ошибка: у неё роль user
# user_2.view_user()  # Доступ для обычного пользователя





# def logging(func):
#     def wrapper(self, *args, **kwargs):
#         # Пропускаем self в выводе, выводим только аргументы
#         print(f'Function: {func.__name__} with arguments: {args} and {kwargs}')
#         result = func(self, *args, **kwargs)
#         return result
#     return wrapper
#
# class Calculator:  # Исправил название класса на правильное (Calculator)
#     def __init__(self):
#         # Просим пользователя ввести данные один раз при создании объекта
#         self._a = int(input('Enter first number: '))
#         self._b = int(input('Enter second number: '))
#
#     @logging
#     def add(self):
#         return self._a + self._b
#
#     @logging
#     def min(self):
#         return self._a - self._b
#
#     @logging
#     def mult(self):
#         return self._a * self._b
#
#     @logging
#     def divide(self):
#         if self._b == 0:
#             return 'Error!! Division by zero.'
#         return self._a / self._b
#
#
# # Создаем объект калькулятора и выполняем операцию деления
# col = Calculator()
# print(f'Result of division: {col.divide()}')

def logging(func):
    def wrapper(self, *args, **kwargs):
        print(f'Function: {func.__name__} argument: {args} and {kwargs}')
        result = func(self, *args, **kwargs)
        return result
    return wrapper

class BankAccounting:
    def __init__(self, balance):
        self._balance = balance

    @logging
    def deposit(self, amount):
        if amount <= 0:
            print('Error!!!')
        else:
            self._balance += amount

    @logging
    def get_money(self, amount):
        if self._balance < amount:
            print('Not enough money!!')
        elif amount <= 0:
            print('Error!!')
        else:
            self._balance -= amount

    def get_balance(self):
        return self._balance  # Возвращаем число вместо строки

money = BankAccounting(100)
money.deposit(150)
money.get_money(150)
print(money.get_balance())  # Теперь метод возвращает число







