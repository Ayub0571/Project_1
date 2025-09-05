# try:
#     with open('data/text_5.txt', 'r', encoding='utf-8') as file:
#         print(file.read())
# except FileNotFoundError:     Обработчик, если файл не найден
#     print('File is not found')
# try:
#     a = 10 / 0
# except ZeroDivisionError:
#     print('Error: you cannot divide to 0')
from fileinput import close, filename


# try:
#     num = int(input('Enter: '))
#     result = 10 // num
#     print(result)
# except ValueError:
#     print('Error: Enter number!!!')
# except ZeroDivisionError:
#     print('Error: you cannot divide to 0')

# try:
#     a = int('abc')
# except Exception as e: Ловаит все ошибки
#     print(f'Error {e}')

# try:
#     user = int(input('Enter: '))
#     print(f"Your number is {user}")
# except ValueError:
#     print('Only number')
# else:
#     print('Everything is right')

# try:
#     num_1 = int(input('Write the number: '))
#     num_2 = int(input('Write the number: '))
#     result = num_1 / num_2
# except ValueError:
#     print('Enter only number')
# except ZeroDivisionError:
#     print("error: you cannot divide to 0")
# else:
#     print(f'Result: {result}')
# finally:
#     print('The program is completed')
# while True:
#     try:
#         user = int(input('Enter number: '))
#         break
#     except ValueError:
#         print('Only number')
# print(f'The task is done, the result is: {user}')

# def file_reader(filename_s):
#     try:
#         with open(filename_s, 'r', encoding='utf-8') as file:
#              content = file.read()
#              print(content)
#     except FileNotFoundError:
#         print(f'The {filename_s} was not found')
#     except UnicodeError:
#         print(f'Error in {filename_s}, wrong coding')
# file_reader('data/text.txt')
# while True:
#     try:
#         num_1 = int(input('Enter number: '))
#         num_2 = int(input('Enter number: '))
#         result = num_1 / num_2
#     except ZeroDivisionError:
#         print('You cannot divide to 0')
#     except ValueError:
#         print('Please, enter only number')
#     else:
#         print(result)
#         break
#     finally:
#         print('The task is done')
# while True:
#     try:
#         user = input('Enter: ')
#         with open(user, 'r', encoding='utf-8') as file:
#             content = file.read()
#             print(content)
#             break
#     except FileNotFoundError:
#         print('The is not found')
#     except PermissionError:
#         print('You do not have permission')







