def num(a):
    return a * a

def greet(name):
    return f'Hello: {name}!'

def even_nums(n):
    return n % 2 == 0

def all_num(nu_m):
    return sum(nu_m)

def loop(sub):
    result = []
    for i in sub:
        if isinstance(i,(int, float)):
            result.append(i * 2)
        else:
            result.append(i)
    return result


def hello(name):
    return f'Hello, {name}!'

def bye(name):
    return f'Bye, {name}!'

def add(a,b):
    return  a + b

class Worker:
    def __init__(self, name, age, salary):
        self.__name = name
        self.__age = age
        self.__salary = salary


    def get_role(self):
        return 'Employee'

    def __str__(self):
        return f'{self.__name} - {self.__age} - {self.__salary} - {self.get_role()}'



class Manager(Worker):
    def get_role(self):
        return 'Manager'

class Developer(Worker):
    def get_role(self):
        return 'Developer'

