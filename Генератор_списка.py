# Генератор списка — это короткая запись для создания нового списка.
# new_list = [i for i in range(5)]
# print(new_list)

# def text(num_s):
#     sum_n = []
#     for i in num_s:
#         if i % 2 == 0:
#             sum_n.append(i)
#     print(sum_n)
#     return sum_n
#
# text([1,2,3,4,5,6])

# def text(word):
#     new_word = {}
#     for i in word.lower():
#         if i in new_word:
#             new_word[i] += 1
#         else:
#             new_word[i] = 1
#     print(new_word)
#     return new_word
# text('Hello')

# def text_1(kye_s):
#     set_1 = set(kye_s)
#     print(set_1)
#     return set_1
# text_1([1,2,1,2,3,3,4,55])

# def nums(list_1, list_2):
#     set_1 = set(list_1)
#     set_2 = set(list_2)
#     common = list(set_1 & set_2)
#     print(common)
#     return common
# nums([1,23,2,1,1,22,2,2],[1,23,2,1,1,22,2,2])

# def num_s(sum_s):
#     right_num = []
#     for i in sum_s:
#         if i > 0:
#             right_num.append(i)
#     print(right_num)
#     return right_num
# num_s([1,23,0,-1,-4])

# def key_s(people):
#     person_1 = {}
#     for value, kyes in people.items():
#         person_1[kyes] = value
#     return person_1
# person = {
# "Alice": 22, "Bob": 30, "Charlie": 35
# }
# a = key_s(person)
# print(a)

# def math_a(three):
#     num_a = []
#     for i in three:
#         if i % 3 == 0:
#             num_a.append(i)
#     print(num_a)
#     return num_a
# math_a([12,45,1,6,8,9])

# def math_two(number_s):
#     even = []
#     odd = []
#     for i in number_s:
#         if i % 3 == 0:
#             even.append(i)
#         else:
#             odd.append(i)
#     print(f'If numbers is even: {even}')
#     print(f'If numbers is odd: {odd}')
#     return even,odd
# math_two([2,3,6,8,9,12,13])

# numbers = [1, 2, 3, 4, 5, 6]
# even_num = list(i for i in numbers if i % 2 == 0)
# print(even_num)

# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# new_sum = [i for i in numbers if i % 2 == 0]
# print(new_sum)

# numbers = [1, 2, 3, 4, 5, 6, 7, 8]
# new_sum = [i ** 2 for i in numbers if i > 5]
# print(new_sum)

# words = ["hello", "world", "python", "list"]
# new_info = [i.upper() for i in words]
# print(new_info)

# numbers = [1, 2, 2, 4, 5, 6, 6, 8, 8, 10]
# new_list = {i for i in numbers}
# print(new_list)

# words = ["cat", "hello", "dog", "python", "a"]
# new_list = [i for i in words if len(i) > 3]
# print(new_list)

# list1 = [1, 2, 3, 4, 5]
# list2 = [6, 7, 8, 9, 10]
# list3 = list1 + list2
# new_list = [i for i in list3 if i % 2 == 0]
# print(new_list)

# numbers = [1, 2, 3, 4, 5, 6]
# even = [i for i in numbers if i % 2 == 0]
# odd = [i for i in numbers if i % 2 != 0]
# print(f'Even numbers: {even}')
# print(f'Odd numbers: {odd}')
# new_list = [ i for i in numbers if i % 2 == 0] + [i for i in numbers if i % 2 != 0]
# print(new_list)

# def function(num):
#     # new_list = [i for i in num if i % 2 == 0] + [i for i in num if i % 2 != 0]
#     even = [i for i in num if i % 2 == 0]
#     odd = [i for i in num if i % 2 != 0]
#     print(f'Even numbers: {even}')
#     print(f'Odd numbers: {odd}')
#     return even, odd
# function([12,1,23,5,3,2,6,3,8])

# def fun(num_s):
#     sum_i = []
#     sum_e = []
#     for i in num_s:
#         if i % 2 == 0:
#             sum_i.append(i)
#         else:
#             sum_e.append(i)
#     print(f'Even numbers: {sum_i}')
#     print(f'Odd numbers: {sum_e}')
#     return sum_i,sum_e
# fun([12,1,23,5,3,2,6,3,8])
