# while True:
#     try:
#         num_1 = int(input('Enter: '))
#         num_2 = int(input('Enter: '))
#         result = num_1 / num_2
#     except ZeroDivisionError:
#         print('Do not divide to 0')
#         continue
#     except ValueError:
#         print('Only number')
#         continue
#     else:
#         print(result)
#         break
#     finally:
#         print('The task is done')

# try:
#     with open('data/text.txt', 'r', encoding='utf-8') as file:
#         content = file.read()
# except FileNotFoundError:
#     print('File is not found')
# else:
#     print(content)

# while True:
#     try:
#         user = int(input('Enter: ').strip())
#     except ValueError:
#         print('Not number, please try one more time!!!')
#         continue
#     else:
#         print(user)
#         break
#     finally:
#         print('Done')

# def file_reader():
#     while True:
#         file_name = input('Enter the name of the file: ').strip()
#         try:
#             with open(file_name, 'r', encoding='utf-8') as file:
#                 text = file.read()
#         except FileNotFoundError:
#             print('The file is not found!!')
#             continue
#         except PermissionError:
#             print('You do not have any rights to enter!!')
#             break
#         else:
#             print(text)
#             break
#         finally:
#             print('The prosses is completely done!')
# file_reader()
# while True:
#     try:
#         user = int(input('Enter: '))
#         if user <= 0:
#             raise ValueError('Number must be greater than 0')
#         print(f'Number: {user}')
#         break
#     except ValueError as e:
#         print(f'Error: {e}')
#     finally:
#         print('The code is done')

# def colcolater():
#     try:
#         num_1 = int(input('Enter first number: '))
#         num_2 = int(input('Enter socond number: '))
#         operation = input("Введите операцию (+, -, *, /): ")
#         if operation == '+':
#             print(f'{num_1} + {num_2} = {num_1 + num_2}')
#         elif operation == "-":
#             print(f'{num_1} - {num_2} = {num_1 - num_2}')
#         elif operation == '*':
#             print(f"{num_1} * {num_2} = {num_1 * num_2}")
#         elif operation == '/':
#             if num_1 == 0 or num_2 == 0:
#                 raise ZeroDivisionError
#             print(f'{num_1} / {num_2} = {num_1 / num_2}')
#         else:
#             print("Invalid operation! Please use one of the following: +, -, *, /")
#             return
#     except ZeroDivisionError:
#         print('Error! Cannot divide by zero.')
#     except ValueError:
#         print("Invalid input! Please enter valid numbers.")
#     finally:
#         print('The task is over!!')
# colcolater()

# def user_age():
#     try:
#         age = int(input('Enter: '))
#         if age < 18:
#             raise ValueError('You must be at 18')
#         print('You came in')
#     except ValueError as a:
#         print(f'Failed: {a}')
#
# user_age()

# while True:
#     try:
#         num_1 = int(input('Enter: ').strip())
#         num_2 = int(input('Enter: ').strip())
#         result = num_1 / num_2
#     except ValueError:
#         print('Only numbers!!')
#     except ZeroDivisionError:
#         print('You cannot divide to 0')
#     else:
#         print(f'Result: {result}')
#         break

# def calculator():
#     while True:
#         try:
#
#             num_1 = int(input('Enter: ').strip())
#             num_2 = int(input('Enter: ').strip())
#             operation = input('Enter: (+,-,*,/)')
#             if operation == '+':
#                 result = num_1 + num_2
#                 print(f'{num_1} + {num_2} = {result}')
#             elif operation == '-':
#                 result = num_1 - num_2
#                 print(f'{num_1} - {num_2} = {result}')
#             elif operation == '*':
#                 result = num_1 * num_2
#                 print(f'{num_1} * {num_2} = {result}')
#             elif operation == '/':
#                 if num_2 == 0:
#                     raise ZeroDivisionError('You cannot divite to 0')
#                 result = num_1 / num_2
#                 print(f'{num_1} / {num_2} = {result}')
#                 break
#             else:
#                 print("Invalid operation! Please enter one of the following: +, -, *, /")
#             with open('data/text_6.txt', 'a', encoding='utf-8') as file:
#                 file.write(f"{num_1} {operation} {num_2} = {result}")
#                 break
#         except ZeroDivisionError as e :
#             print(f'Error: {e}')
#             continue
#         except ValueError:
#             print('Only numbers')
#             continue
#         finally:
#             print('Attempt complete.')
#
#     print("\nHistory of calculations:")
#     with open("data/text_6.txt", "r") as file:
#         history = file.readlines()
#         for i in history:
#             print(i.strip())
#
# calculator()

# import os
# def creating_the_file():
#     try:
#         file_1 = input('Enter: ')
#         if os.path.exists(file_1):
#             with open(file_1, 'r', encoding='utf-8') as file:
#                 text = file.read()
#                 print(text)
#         else:
#             with open(file_1, 'w', encoding='utf-8') as file:
#                 content_to_write = "This is a new file created by the program."
#                 file.write(content_to_write)
#                 print(f'File: {file_1}')
#             with open(file_1, 'r', encoding='utf-8') as file:
#                 content = file.read()
#                 print(content)
#     except Exception as e:
#         print(f'Error: {e}')
# creating_the_file()

# while True:
#     try:
#         n = int(input("Enter: "))
#         result = n ** 2
#     except ValueError:
#         print('Only numbers!!')
#     else:
#         print(result)
#         break

# def safe_divide(a,b):
#     try:
#         return a / b
#     except ZeroDivisionError:
#         return "Ошибка: деление на ноль"
#     except TypeError:
#         return 'Ошибка: аргументы должны быть числами'
# print(safe_divide(6,'d'))

# products = {"яблоко": 100, "банан": 50, "апельсин": 70}
# while True:
#     try:
#         user = input('Enter: ').strip().lower()
#         price = products[user]
#         print(f'{user} : {price}')
#         break
#     except KeyError:
#         print('Not found')


# def get_valid_number():
#     while True:
#         try:
#             user = int(input('Enter: '))
#             result = user
#         except ValueError:
#             print('Only numbers')
#         else:
#             return result
#
# list_s = [get_valid_number() for _ in range(5)]
# print(get_valid_number())






