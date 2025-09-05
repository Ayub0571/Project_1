#Обработчик исключений. Конструкция «try - except»
# try:
#     a = int(input('Enter: ')) синтаксис обработчика исключений
#     a +=5
#     print(a)
# except ValueError:
#     print('Enter number!')
from Sets import set_1

# i = 0
# while i == 0:
#     try:
#         i = int(input('Enter: '))
#         i +=5
#         print(i)
#     except ValueError:
#         print('Enter number!')
# try:
#     a = 5 / 1
#     a = int(input())
# except ZeroDivisionError:   Деление на 0
#     print('Dividing to 0')
# except ValueError:          Строка вместо цифр
#     print('Something is wrong')

# try:
#     a = 5 / 1
#     a = int(input())
# except ZeroDivisionError:
#     print('Dividing to 0')
# except ValueError:
#     print('Something is wrong')
# else:                         #Работает, если ошибки не было
#     print('else')
# finally:                      # Сработает в любом случае
#     print('Finally')

# while True:
#     try:
#         a = int(input('N_1: '))
#         b = int(input('N_2: '))
#         result = a / b
#     except ValueError:
#         print('Not num')
#     except ZeroDivisionError:
#         print('Not z by 0')
#     else:
#         print(result)
#         break

# names = ['Ali', 'Ayub', 'Zara', 'Kate', 'Shah', 'Peter', 'John']
# for i, n in enumerate(names, start=1):
#     print(i,n)


# names = ['Ali', 'Zara', 'Tom']
# scores = [80, 95, 70]
# for i, n in zip(names, scores):
#     print(i,n)

# while True:
#     try:
#         a = int(input('N_1: '))
#         result = 100 / a
#     except TypeError:
#         print('Wrong type')
#     except ValueError:
#         print('Not num')
#     except ZeroDivisionError:
#         print('Not z by 0')
#     else:
#         print(result)
#         break
#
# languages = ['Python', 'JavaScript', 'Rust', 'Go']
# for i, n in enumerate(languages, start=1):
#     print(i,n)
#
# names = ['Ayub', 'Ali', 'Zara']
# ages = [25, 22, 19]
# for i,n in zip(names, ages):
#     print(f'{i} is {n} yers old')

users = [
    {'name': 'Ali', 'age': 22, 'score': 78},
    {'name': 'Tom', 'age': 17, 'score': 65},
    {'name': 'Zara', 'age': 19, 'score': 92},
    {'name': 'Ali', 'age': 22, 'score': 78},
    {'name': 'Ayub', 'age': 25, 'score': 85},
    {'name': 'Lina', 'age': 21, 'score': 90}
]

# 1. Filter adults
adults = [i for i in users if i['age'] >= 18]

# 2. Remove duplicates by name
seen = set()
unique_adults = []
for user in adults:
    if user['name'] not in seen:
        seen.add(user['name'])
        unique_adults.append(user)

# 3. Sort by score
sorted_users = sorted(unique_adults, key=lambda x: x['score'], reverse=True)

# 4. Print
print("🎯 Sorted Adults by Score:")
for u in sorted_users:
    print(f"{u['name']} - {u['score']}")

# 5. Ask user for passing score
try:
    pass_score = int(input("Enter the minimum passing score: "))
    print("\n✅ Passed:")
    for u in sorted_users:
        if u['score'] >= pass_score:
            print(f"{u['name']} passed with {u['score']}")
except ValueError:
    print("❌ Invalid number!")

for i, n in enumerate(sorted_users, start=1):
    print(i,n)
