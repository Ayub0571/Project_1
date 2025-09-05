# def fun():
#     try:
#         n = int(input("Enter: "))
#         result = 100 / n
#     except ValueError:
#         return 'Only numbers!!'
#     except ZeroDivisionError:
#         return 'You cannot divide to 0'
#     else:
#         return result
from idlelib.debugobj import myrepr
from xml.sax.saxutils import escape

# def get_number():
#     while True:
#         try:
#             n = int(input("Enter: "))
#             if n == 0:
#               print("You cannot divide to 0! Try again.")
#               continue
#             return n
#         except ValueError:
#             print('Only numbers!!')
#
# def divide_by_100():
#       return 100 / get_number()
#
#
# print(divide_by_100())

# data = {"apple": 50, "banana": 30, "cherry": 100}
# def products():
#     while True:
#         try:
#             user = input('Enter: ').strip().lower()
#             if user == 'exit':
#                 print('Bood bay')
#                 break
#             price = data[user]
#             print(f'{user} : {price}')
#             break
#         except KeyError:
#             print('Not found')
# products()


# data = {"apple": 2, "banana": 10, "cherry": 11}
# while True:
#     try:
#         user = input('Enter: ').strip().lower()
#         user_2 = int(input('Enter: '))
#         price = data[user]
#         print(f'{user.capitalize()} - Price: {price}, Quantity: {user_2}')
#         break
#     except KeyError:
#         print('Error. Not found')
#     except ValueError:
#         print('Ошибка: количество должно быть числом.')

# data = {"apple": 2, "banana": 10, "cherry": 11}
# while True:
#     try:
#         user = input('Enter: ').strip().lower()
#         if user not in data:
#             print('Not found')
#             continue
#         quantity = int(input('Enter: '))
#         prise = data[user]
#         total_price = prise * quantity
#         print(f'Quantity: {quantity}, product: {user},  sum: {total_price}')
#         break
#     except ValueError:
#         print("Error: Quantity must be a number. Try again.")

# items = ["apple", "banana", "apple", "cherry", "banana", "banana"]
# count_s = {}
# for i in items:
#     if i in count_s:
#         count_s[i] += 1
#     else:
#         count_s[i] = 1
# print(count_s)

# data = {"apple": 2, "banana": 10, "cherry": 11}
# max_1 = max(data.values())
# min_1 = min(data.values())
# for Key, Value in data.items():
#
#     if Value == max_1:
#         print(f'Max:{Key} - {Value}')
#     elif Value == min_1:
#         print(f'Min:{Key} - {Value}')

# products = ["apple", "banana", "grape", "apricot", "orange", "pineapple"]
#
# # Ввод части названия
# search_term = input("Введите часть названия товара: ").lower()
#
# # Поиск товаров, в названии которых есть часть
# matching_products = [i for i in products if search_term in i.lower()]
#
# # Вывод результатов
# if matching_products:
#     print("Найденные товары:")
#     for i in matching_products:
#         print(i)
# else:
#     print("Товары не найдены.")

# # for i in range(1,11):
# #     print(i)
# #
# # i = 1
# # while i < 11:
# #     print(i)
# #     i += 1
#
# # def greet(name):
# #     return  f'Hello: {name}'
# # print(greet('Kate!'))
#
#
# perso_n = {
#     'name': 'Alex',
#     'age': 20,
#     'city': 'Moscow'
# }
# students = {"Алиса": 90, "Борис": 78, "Вика": 85}
# def get_score(name, scores):
#     if name in scores:
#         return scores[name]
#     else:
#         return 'Not found'
# print(get_score('Алиса', students))

# students = {"Алиса": 90, "Борис": 78, "Вика": 85}
#
# def add_student(name, score, scores):
#     if name not in scores:
#         scores[name] = score
#         return f'{name}'
#     else:
#         return 'It excits'
# print(add_student('Алиса', 90, students))
# print(add_student('Alex', 100, students))
# print(students)
# students = {"Алиса": 90, "Борис": 78, "Вика": 85}
# def count_students(stud):
#     return len(stud)
# print(count_students(students))

# def dict_s(key, value):
#     if len(key) != len(value):
#         print('They don not equel')
#         return
#     my_dict = dict(zip(key, value))
#     print(my_dict)
#
# keys = ['name','12', 'age', 'city']
# values = ['Alice', 25,'hey', 'New York']
# dict_s(keys, values)

# data = {'name': 'Alice', 'age': 25, 'city': 'New York'}
# for i,el in data.items():
#     print(f'{i}: {el}')

# def dict_s(key, value):
#     if len(key) != len(value):
#         print('Not right')
#         return
#     my_data = dict(zip(key, value))
#     found = False  # флаг, если найдём человека старше 20 лет
#     for i, n in my_data.items():
#         if i == 'age' and isinstance(n, int) and n >= 20:
#             found = True
#             print(my_data)  # выводим весь словарь
#             break  # останавливаем цикл, так как нашли нужного человека
#     if not found:
#         print("В словаре нет людей старше 20 лет")

# def dict_s(dict1, dict2):
#     # Объединяем два словаря, значения из второго словаря заменяют значения из первого
#     my_data = {**dict1, **dict2}
#     print(my_data)
#
# dict1 = {'name': 'Alice', 'age': 25}
# dict2 = {'city': 'New York', 'age': 30}
# dict_s(dict1, dict2)

# def count_elements(list_of_dicts):
#     counts = {}
#     for dictionary in list_of_dicts:
#         for value in dictionary.values():
#             if value in counts:
#                 counts[value] += 1
#             else:
#                 counts[value] = 1
#     return counts
#
# # Пример использования
# list_of_dicts = [
#     {"name": "Alice", "city": "New York"},
#     {"name": "Bob", "city": "London"},
#     {"name": "Alice", "city": "Paris"},
#     {"name": "Charlie", "city": "London"},
# ]
#
# result = count_elements(list_of_dicts)
# print(result)


