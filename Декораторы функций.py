#Декораторы функций
import time
from pprint import pformat


# import webbrowser       #Открывает сайты при запуске
# def funtion(func):
#     def wrapper(url):
#         if '.' in url:
#             func(url)
#         else:
#             print('Wrong url')
#     return wrapper
#
# @funtion            #Декоратор
# def web(url):
#     webbrowser.open(url)
# web('https://itproger.com')

# def decore(fun):
#     def wrapped():
#         print('Beginning')
#         fun()
#         print('Ending')
#     return wrapped
#
# @decore
#
# def say_hello():
#     print('@Hello@')
#
# say_hello()

# def fun_name(fun):
#     def wrapped(*args, **kwargs):
#         print(f'Name is {fun.__name__} with argument {args}, {kwargs}')     #Выводит имя функции
#         restlt = fun(*args, **kwargs)
#         print(f'Result: {restlt}')
#         return restlt
#     return wrapped
# @fun_name
# def mult(x,y):
#     return x * y
# print(mult(4,5))

# def secret_mat(fun):
#     def wrapped(user):
#         if user != 'admin':
#             print('You cannot come in')
#             return
#         return fun(user)
#     return wrapped
# @secret_mat
# def matirial(user):
#     print(f'hello {user}, you have permission')
# matirial('user')
# matirial('admin')

# def uppercase_decorator(func):
#     def wrapped():
#         result = func()
#         return result.upper()
#     return wrapped
# @uppercase_decorator
# def word():
#     return 'hello world'
# print(word())

# def uppercase_decorator(fun):
#     def wrapped(*args, **kwargs):
#         result = fun(*args, **kwargs)
#         return result.upper()
#     return wrapped
#
# @uppercase_decorator
# def get_info():
#     return 'hello world'
# print(get_info())

# def only_integers(fun):
#     def wrapped(*args, **kwargs):
#         if not all(isinstance(arg, int) for arg in args):
#             print("Ошибка: аргументы должны быть целыми числами!")
#             return None
#         return fun(*args, **kwargs)
#     return wrapped
#
# @only_integers
# def add(a, b):
#     return a + b
#
# print(add(3, 4))     # 7
# print(add(3, "4"))   # Ошибка: аргументы должны быть целыми числами!
# print(add(5.5, 2))

# def double_result(fun):
#     def wrapped(*args, **kwargs):
#         result = fun(*args, **kwargs)
#         return result * 2
#     return wrapped
#
# @double_result
# def add(a,b):
#     return a + b
# print(add(2,3))

# @double_result
# def hello(name):
#     return f'hello, {name}!'
# print(hello("Kate"))

# def double_result(fun):
#     def wrapped(*args, **kwargs):
#         result = fun(*args, **kwargs)
#         return result * 2 if isinstance(result, (int, float)) else result
#     return wrapped
#
# @double_result
# def get_num(a,b):
#     return a + b
# print(get_num(2,3))
#
# @double_result
# def get_info(name):
#     return f'Hello, {name}'
# print(get_info('John'))

# def greet_decorator(fun):
#     def wrapped(*args, **kwargs):
#         print('Soon: ')
#         fun(*args, **kwargs)
#         print('Hello!')
#     return wrapped
#
# @greet_decorator
# def say_hello(name):
#     print(f'{name}')
# say_hello('Tom')

# def validate_positive(fun):
#     def wrapped(*args, **kwargs):
#         result = fun(*args, **kwargs)
#         if result < 0:
#             print('Ошибка: аргументы должны быть положительными!')
#             return None
#         return result
#     return wrapped
# @validate_positive
# def get_info(a,b):
#     return a * b
# print(get_info(3,3))
# print(get_info(0,8))
# print(get_info(-4,7))

# def count_executions(fun):
#     count = 0
#     def wrapped(*args, **kwargs):
#         nonlocal count
#         count += 1
#         print(f'funtion {fun.__name__} was called {count} times')
#         return fun(*args, **kwargs)
#     return wrapped
#
# @count_executions
# def say_hello():
#     print('Привет')
# say_hello()
# say_hello()
# say_hello()

# def count_executions(fun):
#     def wrapped(*args, **kwargs):
#         wrapped.count_1 += 1  # Увеличиваем счетчик
#         print(f'{wrapped.count_1}')  # Печатаем количество вызовов
#         return fun(*args, **kwargs)  # Вызываем оригинальную функцию
#     wrapped.count_1 = 0  # Инициализируем счетчик
#     return wrapped
#
# @count_executions
# def get_info():
#     print('Hello')
#
# get_info()
# get_info()
# get_info()
import datetime
def measure_time(fun):
    def wrapped(*args, **kwargs):
        start_time = time.time()
        result = fun(*args, **kwargs)
        end_time = time.time()
        print(f'{end_time} - {start_time}')
        return result
    return wrapped

@measure_time
def time_1():
    time.sleep(2)
time_1()



