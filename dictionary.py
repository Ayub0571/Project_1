#dict Словари {}
from platform import mac_ver
from pprint import pformat
from tkinter.font import names

from OOP import person

# coountry = {'code': 'RU', 'name': 'Russion', 'popelation': 144}
# print(coountry['code'])
#coountry = dict(code='Ru', name='Russion')
# print(coountry)
# print(coountry.items())
# for key, value in coountry.items():
#     print(key, " - ", value) Перебирает ключи и значение
# print(coountry.get('name') == ['name']) работают одинаково
# coountry.clear() очищает весь словарь
# coountry.pop('name') удаляет по названию
# coountry.popitem() удаляет последний элемент
# print(coountry.keys()) получаем только ключи
# print(coountry.values()) получаем значение
# print(coountry.items()) получаем и то и то

# for i, el in phone_book.items():
#     print(f'Result {i}:{el}')

# phone_book = {
#     'John': '+3262334323',
#     'Kate': '+4574356234',
#     'Ivan': '+5473453433'
# }
#
# phone_book['Сергей'] = '+345236567'
# phone_book['Ivan'] = '+123456789'
# del phone_book['John']
# print('Kate' in phone_book)
# print(phone_book)
#
# person = {
#     'male' : {
#     'name': 'John',
#     'sex': 'Male',
#     'age': 25,
#     'workplace': 'Doctor',
#     'number': [+2345152345, +4534534523]
# },
#  'female':
#  {
#     'name': 'Kate',
#     'sex': 'Female',
#     'age': 25,
#     'workplace': ['Teacher', 'Headteacher'],
#     'number': [+1545152345, +7834534523]
#  }
# }
#
# new_data = {
#     'grandfather': {
#         'name': 'Paul',
#         'sex': 'Male',
#         'age': 70,
#         'workplace': 'Retired',
#         'number': [987654321]
#     }
# }
# person.update(new_data)
# print(person['male']['number'])


# i = 0
# items = list(people.items())
# while i < len(items):
#     name, age = items[i]
#     print(name,age)
#     i += 1


# word = input('Write: ')
# num = {}
# for i in word:
#     if i in num:
#         num[i] += 1
#     else:
#         num[i] = 1
# print('Колличество слов: ')
# print(num)

# # user = input('Enter: ')
# animals = {
#     'birds': 'птицы',
#     'cat': 'кошка',
#     'dog': 'собака'
# }
# if user in animals:
#     print(f'Rusult:  {animals[user]}')
# else:
#     print('Перевод не найден')

# for eng, rus in animals.items():
#     print(f' {eng} -> {rus}')

# user_data = input('Enter: ')
# family = {
#
#     'father': 'папа',
#     'mother': 'мама',
#     'brother': 'брат',
#     'sister': 'сестра'
# }
#
# if user_data in family:
#     print(family[user_data])

# people = {
#     'John': 25,
#     'Boris': 30,
#     'Tom': 32
# }
# people['Ivan'] = 18
# del people['John']
# people['Boris'] = 55
# print(people)

# frouts = {
#     'apple': 100,
#     'banane': 240,
#     'date': 120,
#
# }
# if 'груша' in frouts:
#     print('Yes')
# else:
#     frouts['груша'] = 150
#     print(frouts)

# frout = ['apple', 'banane', 'pear']
# num = {}
# for i in frout:
#     if i in num:
#         num[i] += 1
#     else:
#         num[i] = 1
# print(num)

# text = input('Enter: ')
# num = {}
# word = text.split()
# for i in word:
#     if i in num:
#         num[i] += 1
#     else:
#         num[i] = 1
# print(num)

# people = {
#     'Anna': 18,
#     'Pete': 20,
#     'Harry':17,
#     'John': 32,
#     'Jiny': 19
# }
# #
# adult = {}
# for name, age in people.items():
#     if age >= 18:
#         adult[name] = age
# print(adult)

# products = {
#     'Телефон': 800,
#     "Наушники": 50,
#     "Часы": 120,
#     "Ноутбук": 1500,
#     "Мышь": 30,
#     "Клавиатура": 80
# }
# expensive = {}
# cheap = {}
# for goods, prise in products.items():
#     if prise >= 100:
#         expensive[goods] = prise
#     else:
#         cheap[goods] = prise
# print(f"Expensive goods: {expensive}")
# print(f'Cheap goods: {cheap}')

# text = 'Hello World!'
# tex = {}
# for i in text:
#     if i in tex:
#         tex[i] += 1
#     else:
#         tex[i] = 1
# print(tex)


# countries = {
#     "Россия": 144,
#     "США": 331,
#     "Китай": 1402,
#     "Индия": 1393,
#     "Бразилия": 213
# }
#
# max_pop = max(countries.values())
# min_pop = min(countries.values())
# for country, population in countries.items():
#     if population == max_pop:
#         print(f' {country} больше всех')
#     else:
#         population == min_pop
#         print(f' {country} less')

# countries = {
#     "Россия": 144,
#     "США": 331,
#     "Китай": 1402,
#     "Индия": 1393,
#     "Бразилия": 213,
#     "Канада": 274,
#     "Пакистан": 890
# }
#
# max_pop = max(countries.values())
# min_pop = min(countries.values())
# for country, pop in countries.items():
#     if pop == max_pop:
#         print(f'{country} it the largest city it has over {pop}mil')
#     elif pop == min_pop:
#         print(f"{country} is smollest city it has only {pop}mil")

# ages = {
#     "Анна": 25,
#     "Пётр": 30,
#     "Иван": 19,
#     "Мария": 22,
#     "Ольга": 41
# }
# even = 0
# odd = 0
# for name, age in ages.items():
#     if age % 2 == 0:
#         even +=1
#     else:
#         odd += 1
# i = 0
# information = list(ages.items())
# even = 0
# odd = 0
# while i < len(information):
#     name, age = information[i]
#     if age % 2 == 0:
#         even +=1
#     else:
#         odd += 1
#     i += 1
# print(f'Четные: {even}')
# print(f'Нечетные: {odd}')

# even = {}
# odd = {}
# for name, age in ages.items():
#     if age % 2 == 0:
#         even[name] = age
#     else:
#         odd[name] = age
# print(f'Четные: {even}')
# print(f'Нечетные: {odd}')

# per = {'name': 'Ayub', 'age': 25, 'country': 'Kyrgyzstan'}
# for i in per.keys():
#     print(i)
#
# per['age'] = 26
# per['language'] = 'Python'
# print(per)

# people = [
#     {'name': 'Naruto', 'age': 17, 'city': 'Konoha'},
#     {'name': 'Sakura', 'age': 18, 'city': 'Konoha'},
#     {'name': 'Sasuke', 'age': 17, 'city': 'Konoha'},
#     {'name': 'Kakashi', 'age': 30, 'city': 'Konoha'},
#     {'name': 'Itachi', 'age': 21, 'city': 'Akatsuki'},
#     {'name': 'Gaara', 'age': 20, 'city': 'Suna'},
#     {'name': 'Hinata', 'age': 16, 'city': 'Konoha'},
#     {'name': 'Deidara', 'age': 19, 'city': 'Akatsuki'},
#     {'name': 'Temari', 'age': 22, 'city': 'Suna'},
#     {'name': 'Shikamaru', 'age': 18, 'city': 'Konoha'}
# ]

# counter = 0
# for i in people:
#     if i['age'] < 28:
#         counter += 1
# print(counter)

# for i in people:
#     if i['city'] == 'Akatsuki':
#         print(i['name'])

# for i in people:
#     if len(i['name']) <= 6:
#         print(i['name'])


# for i in people:
#     print('People')
#     for key, value in i.items():
#         print(f'{key}: {value}')

# for i in people:
#     if i['city'] == 'Suna':
#         print(i['name'])


# characters = [
#     {'name': 'Alice', 'age': 28, 'city': 'Wonderland', 'job': 'Adventurer'},
#     {'name': 'Bob', 'age': 35, 'city': 'Builderstown', 'job': 'Builder'},
#     {'name': 'Charlie', 'age': 22, 'city': 'Chocolate Factory', 'job': 'Worker'},
#     {'name': 'Diana', 'age': 30, 'city': 'Themyscira', 'job': 'Warrior'},
#     {'name': 'Eve', 'age': 26, 'city': 'Cyberspace', 'job': 'Hacker'},
#     {'name': 'Frank', 'age': 40, 'city': 'Oceanview', 'job': 'Fisherman'},
#     {'name': 'Grace', 'age': 27, 'city': 'Techville', 'job': 'Engineer'},
#     {'name': 'Hank', 'age': 33, 'city': 'Farmtown', 'job': 'Farmer'}
# ]
#
# for i in characters:
#     print(f'{i['name']} - {i['job']}')
#     if i['age'] > 30:
#         print(i['name'])

nums = [4, 5, 5, 6, 2, 1, 4, 2, 7]
se_t = set(nums)
print(sorted(se_t) )

# people = {
#     'Ali': 17,
#     'Sara': 21,
#     'Tom': 16,
#     'Zara': 19
# }
# for i,n in people.items():
#     if n >= 18:
#         print(i)
#
# names = ['Tom', 'Kate', 'Samuel', 'Al', 'John', 'Jennifer']
# for i in names:
#     if len(i) >= 6:
#         print(i)
#
# i = 10
# while i > 0:
#     print(i)
#     i -= 1
#
# data = (1, 2, 2, 3)
# lis = list(data)
# print(lis)
# set_ = set(lis)
# print(set_)