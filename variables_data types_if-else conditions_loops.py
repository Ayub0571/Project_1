# for i in range(1,11):
#     print(i)
#
# n = int(input('Enter: '))
# i = 1
# num = 0
# while i <= n:
#     num += i
#     i += 1
# print("Сумма чисел от 1 до", n, "равна:", num)
from itertools import count

from Tuples import numbers
from math_operations import divide

# for i in range(50, 0, -1):
#     if i % 2 == 0:
#         print(i)

# n = int(input('Enter: '))
# for i in range(1, n + 1):
#     for j in range(1,11):
#         print(f'{i} * {j} = {i * j}')
#     print()

# user_name = input('Enter: ')
# print(f'Привет, {user_name}')

# num_1 = int(input('Enter_1: '))
# num_2 = int(input('Enter_2: '))
# operation = input("Choose (+, -, *, /): ")
#
# if operation == '+':
#     print(f'{num_1} + {num_2} = {num_1 + num_2}')
# elif operation == '-':
#     print(f'{num_1} - {num_2} = {num_1 - num_2}')
# elif operation == '*':
#     print(f'{num_1} * {num_2} = {num_1 * num_2}')
# elif operation == '/':
#     if num_2 != 0:
#         print(f'{num_1} / {num_2} = {num_1 / num_2:.2f}')
#     else:
#         print("Ошибка: деление на ноль!")
# else:
#     print("Ошибка: неверная операция!")

# user = int(input('Enter: '))
# if user % 2 == 0:
#     print('Even number')
# else:
#     print('Odd number')
#
# num_1 = int(input('Enter_1: '))
# num_2 = int(input('Enter_2: '))
# num_3 = int(input('Enter_3: '))
# if num_1 >= num_2 and num_1 >= num_3:
#     print(f'Num_1: {num_1}')
# elif num_2 >= num_3 and num_2 >= num_1:
#     print(f'Num_2: {num_2}')
# elif num_3 >= num_2 and num_3 >= num_1:
#     print(f'Num_3: {num_3}')

# num_1 = int(input('Enter_1: '))
# num_2 = int(input('Enter_2: '))
# num_3 = int(input('Enter_3: '))
# maxsim = max(num_1, num_2, num_3)
# print(f'Max_num: {maxsim}')
#
# n = int(input('Enter: '))
# for i in range(1,11):
#     print(f'{n} * {i} = {n * i}')

# try:
#     user = int(input('Enter: '))
#     if user <= 1:
#         print(f"Число {user} не является простым")
#     is_prime = True
#     for i in range(2, user):
#         if user % i == 0:
#             is_prime = False
#             break
#     if is_prime:
#         print(f"Число {user} является простым")
#     else:
#         print(f"Число {user} не является простым")
# except ValueError:
#     print('Введите целое положительное число')

# n = input('Enter: ')
# for i in n:
#     for j in n:
#         print(i, j)
#     print()

# for i in range(1,21):
#     if i % 3 == 0:
#         continue
#     print(i ** 2)

# for i in range(1,51):
#     if i % 2 == 0:
#         print(f'{i} - Even')
#     else:
#         print(f'{i} - Odd')

# n = int(input('Enter: '))
# i = 1
# num = 0
# while i <= n:
#     num += i
#     i +=1
# print("Сумма чисел от 1 до", n, "равна:", num)


# for i in range(1, n + 1):
#     print('*' * i )
#
# for i in range(1,21):
#     if i % 2 == 0:
#         print(i)

# import random
#
# # Компьютер загадывает число
# secret_number = random.randint(1,100)
# attempts = 0
# print("Я загадал число от 1 до 100. Попробуйте угадать!")
# while True:
#     guess = int(input('Enter: '))
#     attempts += 1
#
#     if guess < secret_number:
#         print('More')
#     elif guess > secret_number:
#         print('Less')
#     else:
#         print(f'The secret number is {secret_number} for {attempts} attempts!')
#         break

# n = int(input('Enter: '))
# # devided = []
# # for i in range(1, n+1):
# #     if n % i == 0:
# #         devided.append(i)
# # print(f'{n} {devided}')
#
# n = int(input('Enter: '))
# divided = [i for i in range(1, n + 1) if n % i == 0]
# print(f'{n} {divided}')

# n = int(input('Enter: '))
# i = 1
# devided = []
# while i <= n:
#     if n % i == 0:
#         devided.append(i)
#     i += 1
# print(f'{n} {devided}')


# n = int(input('Enter: '))
# count_s = [i for i in range(1, n + 1) if i % 2 == 0]
# print(f'{count_s}')

# n = int(input('Enter: '))
# count_s = [i for i in range(1, n + 1) if i % 3 == 0 or i % 5 == 0]
# sum_s = sum(count_s)
# print(f"Сумма чисел, делящихся на 3 или 5: {sum_s}")

# word = 'abcdef'
# word_2 = 'abca'
# set_1 = set(word)
# set_2 = set(word_2)
# unique_in_word_1 = len(word) == len(set_1)
# unique_in_word_2 = len(word_2) == len(set_2)
# print(unique_in_word_1)
# print(unique_in_word_2)

# list_1 = [1, 2, 3, 4, 5, 3]
# seen = set()
# for i in list_1:
#     if i in seen:
#         print(i)
#         break
#     seen.add(i)


