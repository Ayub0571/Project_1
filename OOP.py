#OOP
class Cat:
    name = None
    age = None
    isHappy = None

    def set_data(self, name, age, isHappy):
        self.name = name
        self.age = age
        self.isHappy = isHappy
    def get_data(self):
        print(self.name, 'age:', self.age, '. Happy:', self.isHappy)



cat_1 = Cat()
cat_1.set_data('Barsic', 3, True)


cat_2 = Cat()
cat_2.set_data('Jolen',2,False)
# cat_2.name = "Japan"
# cat_2.age = 2
# cat_2.isHappy = False

# print(cat_1.name)
# print(cat_2.name)
cat_1.get_data()
cat_2.get_data()

class person:
    name = None
    age = None
    def get_data(self, name, age):
        self.name = name
        self.age = age
    def say_hello(self):
        print('Привет меня зовут:', self.name, 'мне:',self.age, "лет")

person_1 = person()
person_1.get_data('Jong', 20)
person_1.say_hello()
