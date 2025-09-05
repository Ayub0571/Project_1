# numbers = [1, 2, 2, 3, 4, 4, 5, 6, 6]
# set_1 = set(numbers)
# set_1.remove(3)
# set_1.add(8)
# print(set_1)
from Tuples import numbers

# numbers = [1, 2, 2, 3, 4, 4, 5, 6, 6, 7,8,9,10,11,12,13,14,15,16,17,18,19,20]
# set_1 = set(numbers)
# for i in set_1.copy():
#     if i % 3 == 0:
#         set_1.remove(i)
# print(set_1)

# numbers = [1, 2, 2, 3, 4, 4, 5, 6, 6, 7,8,9,10,11,12,13,14,15,16,17,18,19,20]
# set_1 = set(numbers)
# list_1= [i for i in set_1 if i % 3 != 0]
# print(list_1)

# numbers = [1, 2, 2, 3, 4, 4, 5, 6, 6, 7,8,9,10,11,12,13,14,15,16,17,18,19,20]
# set_1 = set(numbers)
# data = (4,8,12,16,20)
# for i in set_1.copy():
#     if i in data:
#         set_1.remove(i)
# print(set_1)

# numbers = [1, 2, 3, 4, 5, 6, 7,8,9,10,11,12,13,14,15,16,17,18,19,20]
# set_1 = tuple(numbers)
# common = list(set_1[0:5] + set_1[5:10] + set_1[-3:])
# list_1 = []
# list_2 = []
# list_3 = []
# for i in common:
#     if i % 2 == 0:
#         list_1.append(i)
#     if i % 3 == 0:
#         list_2.append(i)
#     if i % 10 == 0:
#         list_3.append(i)
# print(list_1)
# print(list_2)
# print(list_3)

# numbers = [1, 2, 3, 4, 5, 6, 7,8,9,10,11,12,13,14,15,16,17,18,19,20]
# set_1 = tuple(numbers)
# common = list(set_1[0:5] + set_1[5:10] + set_1[-3:])
# list_1 = [i for i in common if i % 2 == 0 or i % 3 == 0]
# print(list_1)
# list_2 = [i for i in common if i % 2 == 0]
# print(list_2)
# list_3 = [i for i in common if i > 5 and i < 15]
# print(list_3)

#numbers_1 = range(1,21)
# even = [i for i in numbers_1 if i % 2 == 0]
# odd = [i for i in numbers_1 if i % 2 != 0]
# print(even)
# print(odd)

# evens, odds = [], []
# [evens.append(i) if i % 2 == 0 else odds.append(i) for i in numbers]
# print(evens)
# print(odds)

# key_s = {'even': [], 'odd': []}
# [key_s['even'].append(i) if i %2 == 0 else key_s['odd'].append(i) for i in numbers ]
# print(key_s['even'])
# print(key_s['odd'])

# num_2 = [1, 2, 3, 4, 5, 6, 7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45]
# multiples_of_2 = [i for i in num_2 if i % 2 == 0]
# multiples_of_3 = [i for i in num_2 if i % 3 == 0]
# other = [i for i in num_2 if i % 2 != 0 and i % 3 != 0]
# print(multiples_of_2)
# print(multiples_of_3)
# print(other)

# num_2 = range(1,51)
# set_1 = tuple(num_2)
# print(set_1[0:10])
# print(set_1[19:30])
# print(set_1[-5:])
# combanation = set(list(set_1[0:10]) + list(set_1[19:30]) + list(set_1[-5:]))
# list_1 = [i for i in combanation if i % 2 == 0]
# list_2 = [i for i in combanation if i % 3 != 0]
# print(list_1)
# print(list_2)
