#math.ceil - округление вверх
#math.floor - округление вниз
# import math
# while True:
#     try:
#         user = int(input('Enter: '))
#         print(math.ceil(math.sqrt(user)))
#     except ValueError:
#         print('Only whole numbers!!')

import random
import string
from calendar import month
from pprint import pformat
from random import randrange, randint

import math_operations
# def password(length=8):
#     characters = string.ascii_letters + string.digits
#     pass_2 = ''.join(random.choice(characters) for i in range(length))
#     return pass_2
# print(password(12))

# import datetime as data
# def time(time_1):
#     return time_1[::-1]
# week = data.datetime.now().strftime("%Y-%m-%d ")
# print(time(week))

# import os
#
# def file(file_name):
#     if os.path.exists(file_name):
#         with open(file_name, 'r', encoding='utf-8') as file_2:
#             context = file_2.read()
#             print(context)
#     else:
#         with open(file_name, 'w', encoding='utf-8') as file_2:  # Используем 'w', чтобы перезаписать или создать файл
#             file_2.write('Hello my dears!!!')
#
# file('data/dog.txt')

# import time
# def timer():
#     start_time = time.time()
#     while True:
#         passed = time.time() - start_time
#         print(f'Pass time: {passed}, second')
#         time.sleep(1)
#         if input('Enter: ') == '':
#             print('timer is stopped')
#             break
# timer()



# import random
# user = ['apple', 'cheeze', 'tey', 'cup', 'dish', 'love', 'sleep', 'dream', 'lunch', 'bread']
# lis_t = random.choice(user)
# print(lis_t)

# import datetime
#
# # Запрашиваем у пользователя два ввода в формате 'YYYY-MM-DD'
# user_1 = input('Enter_1 (YYYY-MM-DD): ')
# user_2 = input('Enter_2 (YYYY-MM-DD): ')
#
# # Преобразуем введенные строки в объекты datetime
# data_1 = datetime.datetime.strptime(user_1, "%Y-%m-%d")
# data_2 = datetime.datetime.strptime(user_2, "%Y-%m-%d")
#
# # Вычисляем разницу между датами
# difference = data_1 - data_2
#
# # Выводим разницу в днях
# print(f"Разница между датами: {difference.days} дней")

# import random
# num = random.randint(1,100)
# print(num)

# import datetime
# corrant_data = datetime.datetime.now()
# fomat = corrant_data.strftime('%Y-%M-%D %H:%M:%S')
# print(fomat)

# import random
# num = [random.randint(1,100) for i in range (5)]
# max_1 = max(num)
# print(max_1)

# import math
# import random
# user = float(input('Enter: '))
# user_2 = math.ceil(math.sqrt(user))
# print(f'Input: {user} = {user_2}')
#
# random_is = random.randint(1,100)
# print(random_is)

# import math_operations
# import random_operations
# user_1 = float(input('Enter: '))
# user_2 = float(input('Enter: '))
# result_add = math_operations.add(user_1,user_2)
# relult_mines = math_operations.mines(user_1,user_2)
# rand = random_operations.random_get(1,100)
# print(result_add)
# print(relult_mines)
# print(rand)

#
# # Текущая дата и время
# data_1 = datetime.datetime.now()
#
# # Запрашиваем у пользователя дату
# user_date = input("Введите дату в формате ДД-ММ-ГГГГ: ")
#
# # Преобразуем строку в объект даты
# data_2 = datetime.datetime.strptime(user_date, "%d-%m-%Y")
#
# # Вычисляем разницу между датами
# date_difference = data_2 - data_1
#
# # Получаем день недели для введенной даты
# day_of_week = data_2.strftime('%A')  # Это вернет, например, 'Monday'
#
# # Выводим результаты
# print(f"Количество дней до введенной даты: {date_difference.days}")
# print(f"День недели: {day_of_week}")


# data_1 = '11-02-2025'
# corrent = datetime.datetime.strptime(data_1, '%d-%m-%Y')
# corrent_2 = corrent.strftime('%d-%m-%Y')
# print(corrent)

# current = datetime.datetime.today()
# today_s = current.strftime('%H-%M-%S')
# print(today_s)

# today_s_data = datetime.date.today()
# future_data = datetime.date(2025, 12,31)
# diffrence = future_data - today_s_data
# print(diffrence)

# now = datetime.datetime.now()
# # months = {
# #     1: 'January', 2: 'Fabruary', 3: 'March', 4: 'April',
# #     5: 'May', 6: 'June', 7: 'Julay', 8: 'August',
# #     9: 'September', 10: 'October', 11: 'October', 12: 'December'
# # }
# day = now.day
# month = now.strftime('%B')
# year = now.year
# time = now.strftime('%H:%M')
# print(f'Today: {day} {month} {year} year time: {time}')

# user = input('Number: ')
# while True:
#     try:
#         user = int(user)
#         if user % 2 == 0:
#             print('Even number!')
#         else:
#             print('Odd number')
#         break
#     except ValueError:
#         print('Error: Enter only numbers')
#         user = input('Number: ')

# lis_t = [2,6,1,8]
# max_1 = max(lis_t)
# min_1 = min(lis_t)
# print(f'Max: {max_1}, Min: {min_1}')
#
# num = (1,2,3,4,5)
# num_1 = num + (6,)
# print(num_1)

# for i in range(1, 100):
#     if i % 3 == 0 and i % 5 == 0:
#         print("FizzBuzz")
#     elif i % 3 == 0:
#         print("Fizz")
#     elif i % 5 == 0:
#         print("Buzz")

# user_1 = int(input('user_1: '))
# user_2 = int(input('user_2: '))
# user_3 = int(input('user_3: '))
# if user_1 >= user_2 and user_3 >= user_1:
#     print(f'Result: {user_1}')
# elif user_2 >= user_1 and user_2 >= user_3:
#     print(f'Result: {user_2}')
# else:
#     print(f'Result: {user_3}')

# def word_len(word):
#     return len(word)
# print(word_len('Python'))
#
# def middle_num(num):
#     return sum(num) / len(num)
# print(middle_num([12,2,43,1,7]))

# list_s = [i ** 2 for i in range(1,10)]
# print(list_s)

import datetime
text = datetime.datetime.now()
print(text)