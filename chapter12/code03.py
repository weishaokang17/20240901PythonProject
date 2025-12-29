class Student(object):

    grade = '1班' # 类属性
    student_number = 0

    def __init__(self,name,age,height,weight,city): # 初始化函数(构造函数)
        self.name = name # 实例属性
        self.age = age
        self.height = height
        self.weight = weight
        self.city = city
        Student.student_number += 1


kevin = Student('kevin',24,174.5,72.5,'成都')
print(kevin.__dict__)

print('欢迎第 %d 个学生 加入'%Student.student_number)

kevin = Student('tom',23,172.5,70.5,'重庆')

print('欢迎第 %d 个学生 加入'%Student.student_number)



class Weapon(object):
    numbers = 0
    max_damage = 10000
    levels = ['青铜','白银','黄金','钻石','王者']

    def __init__(self,name,damage,level):
        self.name = name

        if damage>Weapon.max_damage:
            raise Exception('最大的伤害值是10000，请重试！')
        if level not in Weapon.levels:
            raise Exception('段位设置错误！')
        
        self.damage = damage
        self.level = level
        Weapon.numbers += 1



try:
    gun = Weapon('magic',10000,'王者')
    print(Weapon.numbers)
    arrow = Weapon('arrow',450,'青铜')
    print(Weapon.numbers)
except Exception as e:
    print(e)


