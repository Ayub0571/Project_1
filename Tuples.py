# Новая тема: Кортежи
# data = (4,5,3,6,'Hello', True)
# data[0] = 5 No
# print(data[1:5])
# print(data.count(6))
# print(len(data))
# data = [4,5,3,6,'Hello', True]
# new_data = tuple(data) преоброзователь из списка в кортеж
# word = tuple("hello world") из слова в кортеж

# colors = ("red", "green", "blue", "yellow")
# r,g,b,*y = colors Выводит элементы штучно, но если их много напо поставить "*" перед переменной
# print(r)
# print(g)
# print(b)
# print(y)


# numbers = (34, 12, 56, 78, 23, 45)
# minim = min(numbers) так вызываются функции
# maxim = max(numbers)
# print(minim)
# print(maxim)

# data = (4,5,3,6,'Hello', True)
# for i in data:
#     print(i)

# c = (1, 3, 5, 7, 9)
# print(7 in c)

# colors = (("red", "green"), ( "blue","yellow"))
# (first_pair, second_pair) = colors
# (r1,g1) = first_pair
# (b1,y1) = second_pair
# print(r1,g1)
# print(b1,y1)

# num = 0
# i = 0
# word = input("Enter: ")
# while i < len(word):
#     num += 1
#     i += 1
# print(f'Num: {num}')

# word = input("Enter: ")
# print(f"Result: {len(word)}")


# letters = ['a','b','c']
# numbers = (1,2,3)
# for num, letters in zip (numbers, letters):
#     print(f'letter: {letters}', f'number: {num}')


# cart = (1, 3, 5, 7, 9)
# i = 0
# while i < len(cart):
#     print(cart[i])
#     i +=1

lis_t = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')
print(lis_t[3])