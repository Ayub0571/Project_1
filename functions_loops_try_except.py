#split(), который разделяет строку по пробелам и возвращает список строк.
# map(int, ...) — применяет функцию int() к каждому элементу списка, чтобы превратить строки в числа.

# def square_or_double(n):
#     try:
#         n = int(n)
#         if n % 2 == 0:
#             return n**2
#         else:
#             return  n *2
#     except ValueError:
#         return 'Error, Not number'
#     except TypeError:
#         return 'Error, number'
#
# def process_numbers(lst):
#     return [square_or_double(i) for i in lst if isinstance(i, (int, float))]
# print(process_numbers([4,1,4.5,'sdaf']))
from os import remove

from Tuples import numbers


# def user():
#     try:
#         n = input('Enter: ')
#         if not n.strip():
#             return "Ошибка: Вы не ввели чисел."
#         number_s = list(map(int, n.split()))
#         set_1 = set(number_s)
#         list_1 = [i for i in set_1 if i % 2 == 0]
#         list_2 = [i for i in set_1 if i % 3 == 0]
#         list_3 = [i for i in set_1 if i % 10 == 0]
#         return list_1, list_2, list_3
#     except ValueError:
#         return "Ошибка: Введите только числа, разделённые пробелами."
# print(user())

# def process_numbers():
#     try:
#         n = input('Enter numbers (через пробел): ')
#         if not n.strip():
#             return "Ошибка: Вы не ввели чисел."
#
#         # Преобразуем строку в список чисел
#         number_s = list(map(int, n.split()))
#
#         # Создаём множество для уникальности
#         set_1 = set(number_s)
#
#         # Генераторы списков
#         list_1 = [i for i in set_1 if i % 2 == 0]  # Чётные числа
#         list_2 = [i for i in set_1 if i % 2 != 0]  # Нечётные числа
#         list_3 = [i for i in set_1 if i % 5 == 0]  # Кратные 5
#
#         # Возвращаем все категории
#         return set_1, list_1, list_2, list_3
#     except ValueError:
#         return "Ошибка: Введите только числа, разделённые пробелами."


# def process_numbers():
#     try:
#         n = input('Enter: ')
#         if not n.strip():
#             return 'Enter numbers'
#         number_s = list(map(int, n.split()))
#         set_1 = set(number_s)
#         list_1 = [i for i in set_1 if i % 2 == 0]
#         list_2 = [i for i in set_1 if i % 2 != 0]
#         list_3 = [i for i in set_1 if i % 5 == 0]
#         return list_1, list_1, list_2, list_3
#     except ValueError:
#         return 'Not number'
# print(process_numbers())

# n = input('Enter: ')
# if not n.strip():
#     print('There is no number')
# else:
#     number_s = map(int, n.split())
#     sum_1 = sum(number_s)
#     print(sum_1)

# n = input('Enter numbers separated by spaces: ')
#
# # Переводим строку в список чисел
# number_s = list(map(int, n.split()))
#
# # Удаляем все чётные числа
# odd_numbers = [i for i in number_s if i % 2 != 0]
#
# # Находим максимальное и минимальное число
# if odd_numbers:  # Проверяем, что список не пуст
#     max_1 = max(odd_numbers)
#     min_1 = min(odd_numbers)
#     print("Odd numbers:", odd_numbers)
#     print("Max:", max_1)
#     print("Min:", min_1)
# else:
#     print("No odd numbers found.")

# n = int(input('Enter: '))
# for i in range(1, 11):
#     print(f'{n} * {i} = {n * i}')
# print()

# n = input('Enter: ')
# words = n.lower().split()  # Преобразуем строку в нижний регистр и разделим на слова
# filtered_words = [word for word in words if 'a' not in word]  # Оставляем только слова без буквы 'a'
# print(' '.join(filtered_words))  # Выводим оставшиеся слова чере

# n = input('Enter: ')
# number = list(map(int, n.split()))
# print(number)

# n = input('Enter: ')
# number_s = list(map(int, n.split()))
# list_1 = [i for i in number_s if i % 3 != 0]
# print(list_1)
# print(sum(list_1))

n = input('Enter: ')
if not n.strip():
    print('Error, empry string')
    try:
        number_s = list(map(int, n.split()))
        list_1 = [i for i in number_s if i % 3 == 0 or i % 5 ==0]
        print(list_1)
        if number_s:
            max_1  = max(number_s)
            min_2 = min(number_s)
            print(f'Max: {max_1}')
            print(f'Min: {min_2}')
    except ValueError:
        print('Not number')








