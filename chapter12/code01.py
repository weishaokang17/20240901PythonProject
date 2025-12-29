class Student(object): # Object 基类

    pass






tom = Student() # 类的实例化，即创建对象

print(type(tom)) # <class '__main__.Student'>

print(isinstance(tom, Student)) # True
print(isinstance(tom, object)) # True



