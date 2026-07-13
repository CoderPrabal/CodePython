def func(list_items=[]):
    list_items.append('PYTHON')
    return list_items


print(func())
print(func())


class A:
    def __init__(self, a):
        self.a = a

    # adding two objects
    def __add__(self, o):
        return self.a + o.a


class Person:
    def __init__(self, name, age=0):
        self.name = name
        self.__age = age

    def display(self):
        print(self.name)
        print(self.__age)


person = Person('Dev', 30)

person.display()
print(person.name)
# print(person.__age)

ob1 = A(1)
ob2 = A(2)
ob3 = A("Best")
ob4 = A("One")

print(ob1 + ob2)
print(ob3 + ob4)
