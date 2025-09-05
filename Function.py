# def функции
# def объявляется для создание функции
# def test_func(word):
#     print(word, end="")
#     print('!')
# return a + b Передаем пользователю
# def summa(a,b):
#     # res = a + b
#     return a + b
#
# res = summa(5.6, 7.8)
# print(res)
# print(summa('H','i'))
from itertools import count
from pprint import pformat

from Sets import set_1

# def middle_num(num):
#     return sum(num) / len(num)   Возвращает среднее значение числа
# print(middle_num([12,2,43,1,7]))




# def minimal(l):
#     min_num = l[0]
#     for i in l:
#         if i < min_num:
#             min_num = i
#
#     return min_num
#     print(minimal)
#
# nums_1 = [4,6,3,7,3,8]
# min_1 = minimal(nums_1)
# num_2 = [1.1,2,5.5,3,7,4,8.9]
# min2 =  minimal(num_2)
# if min_1 < min2:
#     print(min_1)
# else:
#     print(min2)

# fun = lambda x,y: x * y Второй вариант
# print(fun(5,5))

# res = fun(5,2) Второй вариант
# print(res)

# def hi(name):
#     print(f'Hello, {name}')
# hi('Jec')

# def sum_1(a,d):
#     lis = a + d
#     print(lis)
# sum_1(5,2)

# def num(a,b):
#     return a * b
# i = num(5,4)
# print(i)

# def hi(name = 'Friend'):
#     print(f'Hello, {name}')
# hi('Kate')

# def i(num):
#     return num ** 2
# sum_1 = i(4)
# print(sum_1)

# def lis(sums):
#     return sum(sums)
# result = lis([10,11,34])
# print(result)

# def word(res):
#     return res[::-1]
# result = word('Hello')
# print(result)

# def num(i):
#     return i % 2 == 0
# print(num(3))

# def data(name, age):
#     return f'Имя: {name}, Возраст: {age}'
# print(data('Ivan', 12))

# def sum_1(a,b):
#     return a + b
# result = sum_1(3,7)
# print(result)
# print(sum_1(-2,8))
# #
# def stab(num):
#     return num ** 2
# print(stab(5))
# print(stab(-4))
#
# def good(sum_g):
#     return sum_g % 2 == 0
# print(good(6))
# print(good(7))

# def len_s(les):
#     return len(les)
# print(len_s('Python'))
# print(len_s(""))

# def alphebet(al):
#     if al.lower() in 'aeiouy':
#        return True
#     else:
#         return False
#
# print(alphebet('i'))
# print(alphebet('t'))
# print(alphebet('q'))

# def num_n(plus):
#     return sum(plus)
# print(num_n([2,4,2,6]))
# print(num_n([12,34,14]))

# def num(num_1):
#     i = 0
#     for n in num_1:
#         if n % 2 == 0:  # Если число чётное
#             i += n
#     if i > 0:
#         return i  # Возвращаем сумму чётных чисел
#     else:
#         return 'There is nothing'
# print(num([1,3,5]))
# print(num([2,4,6]))
#
# def find_num(numbers):
#    max_num = numbers[0]
#    for i in numbers:
#        if i > max_num:
#            max_num = i
#    return max_num
# numbers = [2,3,1,57,8]
# print(find_num(numbers))

# def words(*args):
#     for i in args:
#         print(i)
#     return args
# words(435,53,564)

# def words(a,b,c,d):
#     for i in (a,b,c,d):
#         print(i)
#     return a,b,c,d
# words('appple', 12, 1,0)

# def counter(items):
#     counting = {}
#     for i in items:
#         if i in counting:
#             counting[i] += 1
#         else:
#             counting[i] = 1
#     return items
#
# words =['11', '11','pen','pen', 'apple', 'toy', 'toy']
# print(counter(words))


# def good_sorter(products):
#     expensive = {}
#     cheap = {}
#     for food, prise in products.items():
#         if prise <= 70:
#             expensive[food] = prise
#         else:
#             cheap[food] = prise
#     return expensive, cheap
#
#
#
#
# cheap, expensive = good_sorter({
# 'apple': 50,
#     'per': 45,
#     'pineapple': 100,
#     'cheeze': 43,
#     'milk': 60
# })
#
#
# print(f'Cheap: {cheap}')
# print(f'expensive: {expensive}')

# def person(name, age):
#     print(f"{name} - {age}лет")
# person('Kate', 25)
# person(age=21, name='john')

# def keys(*sums):
#     for i in sums:
#         print(i)
# keys('Apple', 12, True, 4.6)

# def dic(**lis):
#     for i,el in lis.items():
#         print(f' {i}: {el}')

# def hey():
#     name = input('Enter: ')
#     print(f'Hello: {name}!')

# def data():
#     name = input('Enter your name: ')
#     age = input('Enter your age: ')
#     print(f'{name}, your age is {age}')
# data()

# def hi(name, age):
#     print(f'Hi {name}, you are {age}!')
# name = input('Enter your name: ')
# age = input('Enter your age: ')
#
# hi(name,age)

# def coouter(counts):
#     countings = {}
#     for i in counts:
#         if i in countings:
#             countings[i] += 1
#         else:
#             countings[i] = 1
#     print(countings)
#     return countings
# coouter(['11', '11','pen','pen', 'apple', 'toy', 'toy'])

# def  sorting(goods):
#     expensive = {}
#     normal = {}
#     cheap = {}
#     for products, price in goods.items():
#         if price >= 100:
#             expensive[products] = price
#         elif price >= 75:
#             normal[products] = price
#         else:
#             cheap[products] = price
#     print(f"Дорогие товыры: {expensive}!")
#     print(f"Средние товыры: {normal}!")
#     print(f"Дешевые товыры: {cheap}!")
#     return goods
# sorting({
#     "яблоки": 50,
#     "молоко": 80,
#     "хлеб": 40,
#     "сыр": 150,
#     "яйца": 90
# })

# def unique_elements(numbers):
#     return set(numbers)
# result = unique_elements([1,1,2,3,3,5,5])
# print(result)

# def common_elements(list1, list2):
#     set_1 = set(list1)
#     set_2 = set(list2)
#     common = set_1 & set_2
#     return list(common)
# result = common_elements([1,2,1,2,3,4], [1,2,1,2,3,4])
# print(result)


# def greet(name):
#     print(f'Hi {name}')
# greet('Asad')

# def sq(x):
#     return (x + x) * x / x
# result = sq(100)
# print(result)

# nums = [1, 2, 3, 4, 5, 6, 7]
# box = []
# for i in nums:
#     if i % 2 == 0:
#         box.append(i)
# print(box)
#
# num = [i for i in nums if i % 2 == 0]
# print(num)

# def sq(x):
#     return x ** 3
# result = sq(6)
# print(result)
#
# nums = [1, 2, 3, 4, 5, 6, 7]
# print(nums[2:5])
#
# num = [i for i in range(20) if i % 3 == 0]
# print(num)

# users = [
#     {'name': 'Ali', 'age': 22},
#     {'name': 'Tom', 'age': 17},
#     {'name': 'Ayub', 'age': 25},
#     {'name': 'Zara', 'age': 16},
#     {'name': 'John', 'age': 30}
# ]
#
# def is_adalts(user):
#     return user['age'] >= 18
#
# adults = [i for i in users if is_adalts(i)]
# set_2 = set([i['name'] for i in adults])
# print(sorted(set_2))
