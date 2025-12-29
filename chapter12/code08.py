# 多态

class Animal(object):

    def speak(self):
        print('动物的叫声')


class Dog(Animal):
    def speak(self):
        print('汪汪')


class Cat(Animal):
    def speak(self):
        print('喵喵')


class Monkey: #Monkey没有继承 Animal
    def speak(self):
        print('哈哈')

def shout(obj):
    obj.speak()



kitty = Cat()
kitty.speak()

puppy = Dog()
puppy.speak()

animal =  Animal()

shout(animal)

shout(puppy)
shout(kitty)

jingang = Monkey()
shout(jingang)