# def user():
#     while True:
#         try:
#             n = int(input('Enter: '))
#             return n ** 2
#         except ValueError:
#             print('Error, only numbers!')
# print(user())

#
# def user_2():
#     while True:
#         try:
#
#             a = int(input('Enter: '))
#             b = int(input('Enter: '))
#             return a / b
#         except ZeroDivisionError:
#             return 'Ты не можешь делить на 0'
#         except ValueError:
#             print('Only numbers')
# print(user_2())

# students = {}
# def add_student(students, name, score):
#     students[name] = score
#
# add_student(students, "Иван", 90)
# add_student(students, "Мария", 85)
# add_student(students, "Иван", 95)  # Обновит балл Ивану
# print(students)

# def add_student(students, name, score):
#     if not name.strip():
#         print('"Ошибка: имя не может быть пустым"')
#         return
#     if not isinstance(score,int):
#         print("Ошибка: оценка должна быть числом")
#         return
#     if not (0 <= score <= 100):
#         print("Ошибка: оценка должна быть от 0 до 100")
#         return
#     students[name] = score
#     print(f'Student {name} - {score}')
#
# students = {}
#
# add_student(students, "Иван", 90)     # Добавит Иван: 90
# add_student(students, "Мария", 105)   # Ошибка (оценка > 100)
# add_student(students, "", 85)         # Ошибка (пустое имя)
# add_student(students, "Иван", 95)     # Обновит Ивану оценку
#
# print(students)

# def print_high_scores(students, min_score):
#     # Проверка на корректность минимальной оценки
#     if not (0 <= min_score <= 100):
#         print('Ошибка: минимальная оценка должна быть от 0 до 100')
#         return
#
#     # Проходим по словарю и выводим тех, у кого оценка выше min_score
#     found = False  # Флаг для отслеживания, если студентов не найдено
#     for name, score in students.items():
#         if score > min_score:
#             print(f"{name}: {score}")
#             found = True
#
#     if not found:
#         print(f"Нет студентов с баллом выше {min_score}")
#
# students = {"Иван": 85, "Мария": 92, "Петр": 78, "Анна": 89}
# print_high_scores(students, 80)

# def add_student(student, name, score):
#     try:
#         if not name.strip():
#             raise ValueError ("Имя не может быть пустым!")
#         if not isinstance(score, int):
#             raise ValueError ("Оценка должна быть числом!")
#         if not (0 <= score <= 100):
#             raise ValueError ("Оценка должна быть от 0 до 100!")
#
#         student[name] = score
#         print(f"Студент {name} добавлен с оценкой {score}")
#     except ValueError as e:
#         print(f'{e}')
#
# students = {"Иван": 85, "Мария": 92, "Петр": 78}
# add_student(students, "Анна", 89)  # Успешно добавит
# add_student(students, "", 85)      # Ошибка, пустое имя
# add_student(students, "Мария", 105)  # Ошибка, оценка больше 100
# add_student(students, "Петр", "A")  # Ошибка, оценка не число
#
# print(students)

# def print_students(students, min_score):
#     try:
#         if not (0 <= min_score <= 100):
#             raise ValueError ('"Минимальная оценка должна быть от 0 до 100"')
#         for name, score in students.items():
#             if score > min_score:
#                 print(f'Name: {name} - {score}')
#     except ValueError as a:
#         print(f'{a}')
#
# students = {"Иван": 85, "Мария": 92, "Петр": 78, "Анна": 89}
# print_students(students, 80)

# def get_number():
#     while True:
#         try:
#             return int(input('Enter: '))
#         except ValueError:
#             print('Ошибка! Введите число.')
# print(get_number())



