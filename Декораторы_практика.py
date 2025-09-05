# def main(fun):
#     def wrapped():
#         print('Something')
#         fun()                   #Вторая функция
#         print('Someone')
#     return wrapped
#
# @main
# def say_hello():
#     print('Hello')
# say_hello()

# def example(fun):
#     def wrapped(*args, **kwargs):
#         print('Before')
#         result = fun(*args, **kwargs)
#         print('After')
#         return result
#     return wrapped
#
# @example
# def experiment(a,b,c,d):
#     return (a + b) * c / d
# print(experiment(10,10,5,2))

# def method(fun):
#     def wrapped(self, *args, **kwargs):
#         print(f'Method: {fun.__name__} object {self}')
#         return fun(self, *args, **kwargs)
#     return wrapped
#
# class MyClass:
#     @method
#     def greet(self, name):
#         print(f'Hi, {name}!')
# obj = MyClass()
# obj.greet('World!!')

# import time
# def timer(func):
#     def time_s(*args, **kwargs):
#         start = time.time()
#         result = func(*args, **kwargs)
#         end = time.time()
#         print(f'Result: {end - start: .4f}')
#         return result
#     return time_s
#
# @timer
# def time_t(n):
#     time.sleep(n)
#     return f'Time: {n}'
# result = time_t(1)
# print(result)

# def check_num(func):
#     def wrapped(value):
#         if not isinstance(value, (int, float)):
#             print('Error!!!')
#         else:
#            return func(value)
#     return wrapped
#
# @check_num
# def num(numb):
#     print(f'Result: {numb ** 2 :.2f}')
# num(6)
# num(1.1)
# num('akf')

# def call(func):
#     def wrapped():
#         wrapped.calls += 1
#         print(f'times: {wrapped.calls}')
#         func()
#     wrapped.calls = 0
#     return wrapped
#
# @call
# def counter():
#     print('Hello')
# counter()
# counter()
# counter()

# def cache_result(func):
#     cache = {}
#     def wrapper(arg):
#         if arg in cache:
#             print(f"Результат из кеша: {cache[arg]}")
#         else:
#             result = func(arg)
#             cache[arg] = result
#             print(f"Результат вычислен: {result}")
#     return wrapper
#
# def cach(func):
#     cach_s = {}
#     def wrappe(arg):
#         if arg in cach_s:
#             print(f'Reslt from cash: {cach_s[arg]}')
#         else:
#             result = func(arg)
#             cach_s[arg] = result
#             print(f'result: {result}')
#     return wrappe
#
# @cach
# def num(r):
#     return r ** 2
# num(2)
# num(2)

# import functools
# def example(func):
#     @functools.wraps(func)
#     def wrappe(*args, **kwargs):
#         print(f'Code {func.__name__} is working!!')
#         result = func(*args, **kwargs)
#         return result
#     return wrappe
#
# @example
# def say_hey(name):
#     print(f'Hi, {name}')
# say_hey('Lisa')

# import functools
# def mult(func):
#     @functools.wraps(func)
#     def wrappe(*args, **kwargs):
#         result = func(*args, **kwargs) * 2
#         final_s = result ** 2
#         return final_s
#     return wrappe
#
# @mult
# def add(a,b):
#     return a + b
# print(add(3,5))

# import functools
# def mult(func):
#     @functools.wraps(func)
#     def wrapper(*args, **kwargs):
#         result = func(*args, **kwargs) + 10
#         final_s = result * 2
#
#         return final_s
#     return wrapper
#
# @mult
# def add(a,b):
#     return a + b
# print(add(3,5))

# import time
# def timer(func):
#     def wrapper(*args, **kwargs):
#        start = time.time()
#        result = func(*args, **kwargs)
#        end = time.time()
#        print(f'Result: {func.__name__}  {end - start:.4f}')
#        return result
#     return wrapper
#
# @timer
# def time_s(n):
#     time.sleep(n)
#     return f'Time: {n}'
#
#
# result = time_s(1)
# print(result)

# def check_is_num(func):
#     def wrapper(value):
#         if isinstance(value, (int, float)):
#             print('Error!!!')
#         else:
#             return func(value)
#     return wrapper
#
# @check_is_num
# def string(name):
#     print(f'Hello, {name}')
#
# string('Kate')
# string(1)

def counter(func):
    def wrapped():
        wrapped.calls += 1
        print(f'{wrapped.calls}')
        func()
    wrapped.calls = 0
    return wrapped

@counter
def say_hello():
    print('Hi')

say_hello()  # Вызов 1
say_hello()  # Вызов 2


# def call(func):
#     def wrapped():
#         wrapped.calls += 1
#         print(f'times: {wrapped.calls}')
#         func()
#     wrapped.calls = 0
#     return wrapped
#
# @call
# def counter():
#     print('Hello')
# counter()
# counter()
# counter()

