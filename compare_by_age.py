#create a class person with private attributes name and age. compare 2 persons by thier age

class Person:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    def __gt__(self, other):
        return self.__age > other.__age

    def display(self):
        print(f"Name: {self.__name}, Age: {self.__age}")



p1 = Person("Nadiya", 25)
p2 = Person("Aysha", 20)

p1.display()
p2.display()

if p1 > p2:
    print(f"\n{p1._Person__name} is older than {p2._Person__name}.")
else:
    print(f"\n{p2._Person__name} is older than {p1._Person__name}.")
