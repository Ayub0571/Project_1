# with open('examples/text.txt', 'w', encoding='utf-8') as file:
#     file.write('Hi there')
# with open('examples/text.txt', 'r', encoding='utf-8') as file:
#     cont = file.read()
#     print(cont)
import os
from fileinput import filename
from importlib.metadata import files

from pyexpat.errors import messages


# def file_writer(file):
#     data = input('Enter: ')
#     with open(file, 'a') as files:
#         files.write(data)
# file_writer('examples/text_2.txt')
#
# def file_reader(file):
#     if not os.path.exists(file):
#         return 'File is not found'
#     with open(file, 'r') as files:
#         return files.read()
# cont = file_reader('examples/text_2.txt')
# print(cont)

# with open('examples/text_2.txt', 'r', encoding='utf-8') as files:
#     for i in files:
#         print(i.strip())

# lines = ["Первая строка\n", "Вторая строка\n", "Третья строка\n"]
# with open('examples/text.txt', 'w', encoding='utf-8') as file:
#     for i in lines:
#         file.write(i)
#
# lines = ["Первая строка\n", "Вторая строка\n", "Третья строка\n"]
# with open('examples/text.txt', 'w', encoding='utf-8') as file:
#     file.writelines(lines)

# with open('examples/text_2.txt', 'w', encoding='utf-8') as file:
#     for i in range(1,14):
#         file.write(f'{i}\n')

# def file_writer(file):
#     with open(file, 'w', encoding='utf-8') as files:
#         for i in range(5):
#             line = input(f'Enter {i + 1}: ').strip()
#             while not line:  # Проверяем, что строка не пустая
#                 line = input(f'Enter {i + 1} (не оставляйте пустым): ').strip()
#             files.write(line + '\n')
#
# file_writer('examples/text_3.txt')
#
#
# def file_reader(file_name):
#     with open(file_name, 'r', encoding='utf-8') as file_s:
#         print("Содержимое файла:")
#         print(file_s.read())
# file_reader('examples/text_3.txt')

# class Person:
#     def __init__(self, name, age, sex):
#         self._name = name
#         self._age = age
#         self._sex = sex
#
#     def __str__(self):
#         return f'{self._name} | {self._age} | {self._sex}'
#
# people_s = [
#     Person('Kate', 23, 'Female'),
#     Person('John', 40, 'Male'),
#     Person('Amma', 18, 'Female')
# ]
# with open('examples/text.txt', 'w', encoding='utf-8') as file:
#     for i in people_s:
#         file.write(str(i) + '\n')
#
# with open("examples/text.txt", "r", encoding="utf-8") as file:
#     print("Содержимое файла:")
#     for i in people_s:
#         print(i)

# with open('examples/text_2.txt', 'r', encoding='utf-8') as file:
#     for i in file:
#         print(i.strip())

# with open('examples/text_4.txt', 'w', encoding='utf-8') as file:
#     for i in range(1,10):
#         file.write(f'{i}\n')
# with open('examples/text_4.txt', 'r', encoding='utf-8') as file_s:
#     cont = sum(int(i.strip()) for i in file_s)
#     print(cont)
#
# with open('examples/text_5.txt', 'w', encoding='utf-8') as f:
#     f.write('Это исходный файл.\nТут какой-то текст для копирования.')
#
# with open('examples/text_5.txt', 'r', encoding='utf-8') as f1:
#     con = f1.read()
#     print(con)
#
# with open('examples/copy.txt', 'w', encoding='utf-8') as f2:
#     f2.write(con)
#
# with open('examples/copy.txt', 'r', encoding='utf-8') as f3:
#     print(f3.read())

# import shutil
#
# # Копирование содержимого файла text_5.txt в copy.txt
# shutil.copy('examples/text_5.txt', 'examples/copy.txt')
#
# # Чтение и вывод содержимого файла copy.txt
# with open('examples/copy.txt', 'r', encoding='utf-8') as f:
#     print(f.read())

# with open('examples/text_5.txt.txt', 'w', encoding='utf-8') as file_s:
#     file_s.write('Hello, my dear brothers')
#
# def reader():
#     try:
#         with open('examples/text_5.txt.txt', 'r', encoding='utf-8') as f:
#             cont = f.read()
#             user = input('Enter: ')
#             if user in cont:
#                print(f'Word: {user}')
#             else:
#                 print(f'Word: {user} not found')
#     except FileNotFoundError:
#         print("Файл text.txt не найден.")
#     except Exception as e:
#         print(f"Произошла ошибка: {e}")
#
# reader()


# def writer(file_name):
#     data = input('Enter: ')
#     with open(file_name, 'w', encoding='utf-8') as file:
#         file.write(data)
#
# def reader(file_name):
#     with open(file_name, 'r', encoding='utf-8') as file:
#         return file.read()
#
#
# writer('data/aws.txt')
# print(reader('data/aws.txt'))

# class Student:
#     def __init__(self, name, grades):
#         self._name = name
#         self._grades = grades
#
#     def get_middle(self):
#         return sum(self._grades) / len(self._grades)
#
# sudent = [
#     Student('Alex', [4,5,2,8]),
#     Student('Alex', [4,5,2,8]),
#     Student('Alex', [4,5,2,8])
# ]
# for i in sudent:
#     print(f'{i._name}: {i.get_middle()}')

# with open('data/aws.txt', 'w', encoding='utf-8') as file:
#     for i in range(5):
#         file.write(input('ENter: ') + '\n')
#
# with open('data/aws.txt', 'r', encoding='utf-8') as file:
#     com = sum(int(i.strip()) for i in file)
#     print(com)





