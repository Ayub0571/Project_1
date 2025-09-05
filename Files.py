# Работа с файлами за счет Питон
# data = input('Write the text: ')
# file = open('data/text.txt', 'a')
# file.write(data + '\n')
# file.close()



# 'r' — чтение (по умолчанию).
# 'w' —  записывать (если файл есть, сотрется всё содержимое).
# 'a' —  дописывать (не стирая существующий текст)
# 'r+' — чтение и запись.
# 'b' — бинарный режим (например, 'rb', 'wb' для работы с бинарными данными).
# 'x' — создание нового файла, ошибка, если файл уже существует.


# file = open('data/text.txt', 'r')
#
# # print(file.read())
# for i in file:
#     print(i, end="")
# file.close()

# with open('data/text_3.txt', 'w', encoding='utf-8') as file_3:
#     file_3.write('Hi there!')
# with open('data/text_3.txt', 'r') as file_3:
#      context = file_3.read()
# print(context)

# with open('data/text.txt', 'w', encoding='utf-8') as file:
#     file.write('Ale - 85\n')
#     file.write('Kate - 68\n')
#     file.write('Alex - 35\n')
# with open('data/text.txt', 'r', encoding='utf-8') as file:
#     cont = file.read()
#     print(cont)
# with open('data/text.txt', 'a', encoding='utf-8') as file:
#     file.write('Lina - 95\n')

# open('data/text_2.txt', 'w').close()
# pass_counter = 0
# faild_counter = 0
#
# with open('data/text.txt', 'r', encoding='utf-8') as file:
#     for i in file:
#         name, score = i.strip().split(' - ')
#         if int(score) >= 80:
#             print(f'{name} passed with {score}')
#             pass_counter += 1
#         else:
#             # Append failed student to file
#             with open('data/text_2.txt', 'a', encoding='utf-8') as file_f:
#                 file_f.write(f'{name} failed with {score}\n')
#                 faild_counter += 1
# print(f'Pass members: {pass_counter}')
# print(f'Failed members: {faild_counter}')
#
# # After the loop: read and print failed students
# with open('data/text_2.txt', 'r', encoding='utf-8') as file_f:
#     con = file_f.read()
#     print("\n❌ Failed students:")
#     print(con)


# while True:
#     name = input('Enter: ')
#     if name == 'done':
#         break
#     try:
#         score = int(input(f'Enter for name {name}: '))
#         with open('data/text.txt', 'a', encoding='utf-8') as file:
#             file.write(f'{name} - {score}\n')
#     except ValueError:
#         print('Error')



# with open('data/text_2.txt', 'a') as file:
#     data = input('Enter: ')
#     file.write(data + '\n')
# with open('data/text_2.txt', 'r') as file:
#     a = file.read()
#     print(a)

# def file_write(file_name):
#     data = input('Enter: ')
#     with open(file_name, 'w') as file:
#         file.write(data)
# file_write('data/text_2.txt')
#
# def file_read(file_name):
#     with open(file_name, 'r') as file:
#         return file.read()
# context_1 = file_read('data/text_2.txt')
# # print(context_1)
#
# def append_text(filename):
#     data_s = input('Enter: ')
#     with open(filename, 'a') as file:
#         file.write(data_s)
# append_text('data/text_2.txt')
# red = file_read('data/text_2.txt')
# print(red)

# with open('data/text_4.txt', 'w') as file:
#     file.write('hello, death')
# with open('data/text_4.txt', 'a') as file:
#     file.write('\n'+'Hello, dear')
# with open('data/text_4.txt', 'r') as file:
#     print(file.read())

# def file_writing(filename, text):
#     with open(filename, 'a', encoding='utf-8') as file:
#         file.write(text + '\n')
# file_writing('data/text_4.txt', 'Ivan')

# def file_reading(filename):
#     with open(filename, 'r', encoding='utf-8') as file:
#         return  file.read()
# print(file_reading('data/text_4.txt'))

# import os
# def reader_save(filename):
#     if os.path.exists(filename):
#         with open(filename, 'r', encoding='utf-8') as file:
#             return file.read()
#     else:
#         return 'file is not found'
# print(reader_save('data/text_4.txt'))

# def file_writer(filename, text):
#     with open(filename, 'w', encoding='utf-8') as file:
#         return file.write(text)
# file_writer('data/text.txt', 'my dear')

# import os
# def file_reader(filename):
#     if os.path.exists(filename):
#         with open(filename, 'r', encoding='utf-8') as file:
#          return file.read()
#     else:
#         return 'File is not found'
# print(file_reader('data/text1.txt'))

# def append_to_file(filename, text):
#     with open(filename, 'a', encoding='utf-8') as file:
#         return file.write(text)
# append_to_file('data/text.txt', 'Hi, my dear earth!!')

# import os
# def check_file_exists(filename):
#     if os.path.exists(filename):
#         if os.path.isfile(filename):
#             return 'Файл найден'
#         else:
#             return  '⚠ Это папка, а не файл!'
#     else: return 'file is not found'
# print(check_file_exists('text.txt'))

# import os
# def count_lines(filename):
#     if os.path.exists(filename):
#         with open(filename, 'r', encoding='utf-8') as file:
#             return len(file.readlines())
#     else:
#         return 0
# print(count_lines('data/text_4.txt'))

# import os
# def find_word_in_file(filename, word):
#     if os.path.exists(filename):
#         with open(filename, 'r', encoding='utf-8') as file:
#             content = file.read().lower()
#             return word.lower() in content
#     else:
#         return False
# print(find_word_in_file('data/text_4.txt', 'Ivan'))
# import os
# def list_folders(directory):
#     if os.path.exists(directory) and os.path.isdir(directory):
#         return [item for item in os.listdir(directory) if os.path.isdir(os.path.join(directory, item))]
#     else:
#         return '❌ Папка не найдена'
#
# print(list_folders('.venv'))

# def creating_new_file(filename, text):
#     with open(filename, 'w', encoding='utf-8') as file:
#          file.write(text)
#     print(f'File is full: {filename}')
# creating_new_file('data/text_5.txt','New file')












