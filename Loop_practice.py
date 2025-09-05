# i = 0
# while True:
#     num = int(input('Enter: '))
#     if num == 0:
#         break
#     i += num
# print('Sum:', i)

# while True:
#     data = int(input('Enter: '))
#     if data % 2 == 0:
#         print("Четное")
#     else:
#         print('wrong')
#         break

# lis = [10, 15, 20, 25, 30]
# for i in lis:
#     if i > 20:
#         print(i)

# while True:
#     try:
#         num = int(input('Enter: '))
#         print(f'Number {num}')
#         break
#     except ValueError:
#         print("This is not number")

# try:
#     a = int(input("Enter: "))
#     b = int(input("Enter: "))
#     result = a // b
#     print(f'Result: {result}')
# except ZeroDivisionError:
#     print("Ошибка: деление на ноль!")
# except ValueError:
#     print("Ошибка: введено не число!")

# while True:
#     try:
#         data = input('Enter: ')
#         num = int(data)
#         print(f'Вы ввели число: {num}')
#         break
#     except ValueError:
#         print("Не число")
#         continue
#
