# 封装
class User(object):

    def __init__(self, name, age):
        self.name = name
        self.age = age




peter = User('Peter', 20)
print(peter.name)
print(peter.age)

peter.name = 'tom'
peter.age = 24



class Student(object):
    def __init__(self, name, age):
        self._name = name # 以一个下划线开头，是一个受保护的变量，最好不要直接在外部引用，不过外界依然可以直接引用，类似于是一种规范，最好是遵守，但不遵守也行
        self.__age = age # 以两个下划线开头，是一个私有变量，此时外面是不可以直接引用，否则会报错 （这里好像并没有报错，详见DeepSeek 等 AI 的解释说明）

    def show_infos(self):
        print(f'大家好，我的名字叫{self._name},我今年{self.__age}岁了')

    def _show_infos(self):
        print(f'Hello,大家好，我的名字叫{self._name},我今年{self.__age}岁了')

    def __show_infos(self):
        print(f'hi,大家好，我的名字叫{self._name},我今年{self.__age}岁了')

    '''
    方法也一样，
    方法名以一个下划线开头的方法，是一个受保护的方法，最好不要直接在类外部引用，不过外界依然可以直接引用，类似于是一种规范，最好是遵守，但不遵守也行
    方法名以两个下划线开头，是一个私有方法，此时类外面是不可以直接引用，否则会报错
    '''

    def get_age(self):
        return self.__age

    def set_age(self, age):
        if isinstance(age, int) and age >= 0:
            self.__age = age
        else:
            raise Exception('年龄必须是大于等于 0 的整数')

    '''@property这个注解，是把函数当成变量'''
    @property
    def get_name(self):
        return self._name

    @property
    def name(self):
        return self._name

    # 变量的修改器
    @name.setter
    def set_name(self, name):
        self._name = name



lily = Student('lily', 25)
print(lily.__dict__)

lily._name = 'lina'

print(lily.__dict__)

# lily.__age = 27
# print(lily.__age)


print(lily.__dict__) #这一行，会打印 lily这个实例的所有的实例属性，可以看出来，所谓的私有变量 __age，可以认为，本质上是改了个名字，叫_Student__age，
# 换句话说，如果像下面这行一样，lily._Student__age = 24，其实依然可以在外部操作修改私有变量.  同理，私有方法也一样，本质上也是改了方法名字


lily._Student__age = 24
print(lily.__dict__)


lily.show_infos()
lily._show_infos()
#lily.__show_infos()


print(dir(lily)) #该方法，打印lily这个实例对象的，所有实例属性、实例方法


print()
print("+"*200)
print()

kevin = Student('kevin', 17)
print(kevin.__dict__)

kevin.set_age(27)
print(kevin.get_age())
print(kevin.__dict__)

print(kevin.get_name)
print(kevin.name)

kevin.set_name='Garnett'
print(kevin.name)