# #Модули в языке Питон. Создание и работа с модулями
# import time
# time.sleep(3)  #Может заморозить программу на несколько секунд
# print('Hello')

# import datetime as d   С помощью as переименуем в перемен
# print(d.datetime.now().time().hour)  через каждую точку все точнее и точнее

# import sys, os, platform      путь к файлу, характерист, название
# print(platform.system())

# from math import sqrt as s, ceil  конкретная функция. sqrt - корень. ceil - округление
# print(ceil(s(25)))
#
# import math as p
# print(ceil(p.sqrt(100)))

# from modol import add_num as add
# print(add(2,3,1))

# import cowsay as say
# say.draw('Hello','hey')

# import random
# import math
# num = random.randint(1,10)
# sqrt = math.sqrt(num)
# print(num)
# print(f'{sqrt:.2f}')

# import modol as my
# print(my.is_even(10))
# print(my.is_even(9))
# print(my.reverse_string("Hello my world"))

# import datetime as data
# now = data.datetime.now()
# print(now)
# print(f'Today: {now.strftime('%A')}')
#
# year = now.year
# if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
#     print(f"{year} - високосный год")
# else:
#     print(f"{year} - не високосный год") 