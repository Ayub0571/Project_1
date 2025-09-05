# number_1 = []
# for i in range(5):
#     while True:
#         try:
#             num = int(input('ENTER: '))
#             number_1.append(num)
#             break
#         except ValueError:
#             print('Only numbers')
# print(f'Your number: {number_1}')
# print('General num', sum(number_1))

# def user():
#     unic_words = set()
#     for i in range(10):
#         word = input('Enter: ').strip().lower()
#         unic_words.add(word)
#     print(unic_words)
# user()

# students_grade_and_sub = {}  # Словарь для хранения оценок
# coteg = ("математика", "физика", "история")  # Кортеж предметов
#
# for subject in coteg:
#     while True:
#         try:
#             grade = int(input(f"Введите оценку по предмету {subject}: "))
#             break  # Если ввод корректный, выходим из цикла
#         except ValueError:
#             print("❌ Ошибка! Введите число.")
#
#     students_grade_and_sub[subject] = grade  # Записываем в словарь
#
# print("\n📜 Итоговые оценки:")
# for subject, grade in students_grade_and_sub.items():
#     print(f"{subject}: {grade}")

# numbers = []
# for i in range(3):
#     while True:
#         try:
#             user = int(input('Enter: '))
#             numbers.append(user)
#             break
#         except ValueError:
#             print('Only numbers')
# print(numbers)






