class Player(object):

    pass


gerry = Player()

# 实例的属性
gerry.name = "Gerry"
gerry.age = 20
gerry.city='上海'
print(gerry.name, gerry.age, gerry.city)




class Student(object):
    '''
    def __init__(self): # 初始化函数
        print('+'*30)
    '''


    def __init__(self,name,age,height,weight,city): # 初始化函数
        print('-'*30)
        self.name = name
        self.age = age
        self.height = height
        self.weight = weight
        self.city = city

# bob = Student()

alice = Student('alice',22,175.5,70.4,'昆明')
print(alice.name, alice.age, alice.height, alice.weight, alice.city)

alice.city='长沙'
print(alice.name, alice.age, alice.height, alice.weight, alice.city)

# 获取某个对象的所有属性
print(alice.__dict__) # {'name': 'alice', 'age': 22, 'height': 175.5, 'weight': 70.4, 'city': '长沙'}
print(type(alice.__dict__)) # <class 'dict'>



# 学校  名字、城市、类别（高中、初中、小学、幼儿园等等）
class School(object):
    def __init__(self,name,city,level):
        self.name = name
        self.city = city
        self.level = level

senior = School('滑县第一高级中学','安阳','高中')
print(senior.__dict__)