#Множество
# Множество A является подмножеством множества 𝐵 если все элементы из 𝐴 содержатся в B.
# print(A.issubset(B)) - для проверки
# print(A <= B) - второй вариант  # True

# hobbis = set('hello')
# print(hobbis)
from os.path import split
from typing import final

hobbis = {5,6,5,8,8}
hobbis.add('Hey') #Добавляет
hobbis.update(['32', True])
hobbis.remove(True) #Удаляет, если указанного элемента нет в списке
hobbis.discard('Hello') #Удаляет, без ошибок, даже если элемнта нет в списке
hobbis.pop() #Удаляет в конце
# hobbis.clear()
nums = [1,1,22,22,4,4,5]
nums = set(nums) #Создает множество

data = frozenset([5,6,44,7,7,1,1,2])
# print(hobbis)

# lists = {1,1,2,2,3,3,4,5}
# lists_2 = {5,5,6,7,7,8,8}
# new_list = lists | lists_2 Объеденение множеств
# lists_3 = lists & lists_2 пересечение множеств. Берет только элемент что есть и в первом и во втором
# print(2 in lists)
# difrens_list = lists - lists_2 разность множеств. Мы взяли только те элементы из первого множества, которых нет во втором.
# print(difrens_list)
# com_list = list(set_1 ^ set_2) находит уникальные элементы, которые есть только в одном из двух множеств, но не одновременно в обоих.

# lists = [1,1,2,2,3,3,4,5] #Исходник
# lists_2 = [5,5,6,7,7,8,8]
# set_1 = set(lists)
# set_2 = set(lists_2)
# morge_lists = list(set_1 | set_2)
# print(morge_lists)
# pas_list = list(set_1 & set_2)
# print(pas_list)
# diffr_list = list(set_1 - set_2)
# print(diffr_list)
# com_list = list(set_1 ^ set_2)
# print(com_list)

# str1 = "привет"
# str2 = "ветер"
# set_1 = set(str1)
# set_2 = set(str2)
# unic_list = list(set_1 | set_2)
# print(f'Unick letters: {unic_list}')
# both_list = list(set_1 & set_2)
# print(f'both list: {both_list}')
# first_check = list(set_1 - set_2)
# print(f'Есть в первой: {first_check}')

# club_1 = {"Анна", "Борис", "Виктор", "Галина"}
# club_2 = {"Виктор", "Галина", "Дмитрий", "Елена"}
# tugether_list = list(club_1 & club_2)
# print(f'Ходят в оба клуба: {tugether_list}')
# unick_list = list(club_1 ^ club_2)
# print(f'Только один из кружков: {unick_list}')
# first_list = list(club_1 - club_2)
# print(f'Только в первый :{first_list}')

# users = {"admin", "user1", "guest", "new_user"}
# name = input("Введите имя: ")
# if name in users:
#     print(f"Добро пожаловать, {name}!")
# else:
#     print('Вас нет в системе. Хотите зарегистрироваться?')

# text = "Привет, мир! Привет всем, кто изучает Python."
# text_2 = text.lower()
# text_3 = text_2.split()
# text_3 = [word.strip(".,!?") for word in text_3]
# set_list = set(text_3)
# uniq_list = list(set_list)
# print(uniq_list)

# bad_passwords = {"123456", "password", "qwerty", "admin", "letmein"}
# password = input("Введите пароль: ")
# if password in bad_passwords:
#     print('Пароль слишком короткий!')
# elif password == 'myp@ssw0rd':
#     print('Пароль принят!')
# else:
#     print('Пароль нормальный, но не подходит')

# users = {"admin", "user1", "guest"}  # Уже зарегистрированные пользователи
# user = input("Enter your username: ")  # Ввод нового пользователя
# if user in users:
#     print('Добро пожаловать', user)
# else:
#     print('Вас нет в списке. Добавляю вас...')
#     users.add(user)
#     print(user)

# a = {1, 2, 3, 4, 5}
# a.add(6)
# print(a)
# a.discard(3)

# A = {1, 2, 3, 4, 5}
# B = {4, 5, 6, 7, 8}
# a_list = list(A & B)
# print(a_list)
# b_list = list(A | B)
# print(b_list)
# c_list = list(A - B)
# print(c_list)
# d_list = list(A ^ B)
# print(d_list)

# list1 = [1, 2, 3, 4, 5, 6]
# list2 = [4, 5, 6, 7, 8, 9]
# set_1 = set(list1)
# set_2 = set(list2)
# gen_list = list(set_1 ^ set_2)
# print(gen_list)
#
# python_devs = {"Алиса", "Боб", "Денис"}
# java_devs = {"Боб", "Елена", "Федор"}
# a_list = list(python_devs & java_devs)
# print(f'Кто знает оба языка: {a_list}')
# b_list = list(python_devs - java_devs)
# print(f'Только Python: {b_list}')
# c_list = list(python_devs ^ java_devs)
# print(f'Хотя бы один язык: {c_list}')

# set1 = {1, 2, 3, 4, 5}
# set2 = {2, 3}
# # a = set2.issubset(set1) Проверка множества и подмножества
# a = set2 <= set1
# print(a)

# set1 = {1, 2, 3, 4, 5}
# set2 = {3,6,1,9,65}
# set1.difference_update({1,2,3}) #Удвление нескольких элементов
# print(set1)

num = [1, 2, 2, 3, 4, 4, 5]
set_1 = set(num)
set_1.add(6)
set_1.add(2)
print(set_1)


