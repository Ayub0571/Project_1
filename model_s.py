# import exsample_model
# print(exsample_model.greet('Kate'))
# print(exsample_model.num(5))

# from exsample_model import greet
# print(greet('Ali'))

# from exsample_model import num as er
# print(er(5))

# from exsample_model import loop
# print(loop([1, 1.3, '12', True]))

# from exsample_model import hello, bye
# print(hello('Kate'))
# print(bye('Tom'))

# import exsample_model
# from exsample_model import Manager
#
# man = Manager('Kate', 34, 20000)
# print(man)

# from Moduls import checking
#
# print(checking('data/text.txt'))

from datetime import datetime
# now = datetime.now()
# print('Now:', now)
# print('M:', now.month)
# print('Y:', now.year)
# print("Formatted:", now.strftime("%d %B %Y, %H:%M"))
birth_year = int(input("Enter your birth year: "))
current_year = datetime.now().year
age = current_year - birth_year
print(f"You are {age} years old.")

