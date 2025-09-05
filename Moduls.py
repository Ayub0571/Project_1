# import math_operations as math_s
# print(math_s.min_s(12,6))
#
# from math_operations import add, mult, divide, min_s
# print(add(12,2))
# print(mult(12,2))
# print(divide(12,2))
# print(min_s(12,2))

# import random
# num = random.randint(1,10)
# print(num)
# list_s = ['apple', 'banana', 'cherry', 'orange']
# word = random.choice(list_s)
# print(word)
# num_s = [1, 2, 3, 4, 5]
# random.shuffle(num_s)
# print(num_s)

# from datetime import datetime, timedelta
#
#
# data_s = datetime.now()
# print(data_s)
# today = datetime.today()
# funtere = today + timedelta(days=7)
# print(f"Дата через 7 дней: {funtere.strftime('%D-%m')}")

import os
def checking(file_n):
    if os.path.exists(file_n):
        with open(file_n, 'r', encoding='utf-8') as file:
            return file.read()
    else:
        return 'File is not found'

print(checking('data/aws.txt'))
