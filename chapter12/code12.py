'''
学生
教师
班级
课程

'''


class User():
    def __init__(self, name, age, gender, id_numnber):
        self._name = name
        self._age = age
        self._gender = gender
        self._id_numnber = id_numnber

    def show_info(self):
        print('*' * 40)
        print(f'姓名：{self._name},年龄：{self._age},性别：{self._gender},学(工)号：{self._id_numnber}')
        print('*' * 40)


class Student(User):

    def __init__(self, name, age, gender, id_numnber):
        super().__init__(name,age,gender,id_numnber)
        self._courses = []

    def show_info(self):
        super().show_info()
        print(f'该学生的选课信息:')
        if not len(self._courses):
            print('该学生未选择任何课程')
        else:
            for course in self._courses:
                print(course.name)

    @property
    def name(self):
        return self._name

    def add_course(self, course):
        self._courses.append(course)


class Course():

    courses = []

    # 课程名字   课程 id  授课老师   学生列表  课程性质(是否选修)、课程质量
    def __init__(self, name, id_number,teacher,students,type,score):
        self._name = name
        self._id_number = id_number
        self._teacher = teacher
        self._students = students
        self._type = type
        self._score = score
        self._student_number = len(self._students)
        Course.courses.append(self)

    @property
    def name(self):
        return self._name

    def show_info(self):
        print('-' * 90)
        print(f'课程名字:{self._name},授课老师:{self._teacher},课程 id:{self._id_number},课程质量:{self._score}分,该课程是{self._type},学生人数：{self._student_number}')
        print("选择该课程的学生:")
        if not self._students:
            print('空')
        else:
            for i in self._students:
                print(i.name)

        print('-'*90)

    def add_student(self, student):
        if student not in self._students:
            self._students.append(student)
            student.add_course(self)
        else:
            raise Exception('该学生已经选择了该课程')

    def remove_student(self, student):
        if student not in self._students:
            raise Exception('此学生没有选择该课程')
        else:
            self._students.remove(student)

    @classmethod
    def show_courseList(cls):
        for course in Course.courses:
            print(course.name)

class Cla():
    # 班级名称  班级号  辅导员  学生

    def __init__(self, name, id_number,teacher,students):
        self._name = name
        self._id_number = id_number
        self._teacher = teacher
        self._students = students

    def show_info(self):
        print('+' * 40)
        print(f'班级名称{self._name},班级班号{self._id_number},辅导员{self._teacher.name}')
        print('学生信息:')
        if not self._students:
            print('空')
        else:
            for student in self._students:
                print(student.name)
        print('+' * 40)


    def add_student(self, student):
        if student not in self._students:
            self._students.append(student)
        else:
            raise Exception('该学生已进班，请勿重复添加')

    def remove_student(self, student):
        if student in self._students:
            self._students.remove(student)
            return True
        else:
            raise Exception('此学生不在该班级')


class Teacher(User):
    # 属性: 姓名、年龄、性别、工号、是否是导员、班级列表
    def __init__(self, name, age, gender, id_numnber,dao,cla):
        super().__init__(name,age,gender,id_numnber)
        self.dao = dao
        self.cla = cla

    def show_info(self):
        super().show_info()
        print('是否是导员：'+'是' if self.dao else '不是')
        print('辅导班级:')
        if not self.cla:
            print('空')
        else:
            for i in self.cla:
                print(i)
        print('*'*60)

    @property
    def name(self):
        return self._name




bob = Student('Bob',17,True,1249)
bob.show_info()
john = Student('john',14,True,1252)
john.show_info()

tom = Teacher('Tom',57,False,101,False,[])
tom.show_info()

leo = Teacher('Leo',37,False,102,True,['通信工程','自动化'])
leo.show_info()


computer_2 = Cla('计算机二班',1002,leo,[])
computer_2.show_info()


machine_1 = Cla('机械一班',1003,leo,[bob,john])
machine_1.show_info()

rose = Student('Rose',18,False,1269)
machine_1.add_student(rose)

machine_1.show_info()

machine_1.remove_student(john)
machine_1.show_info()


python_course = Course('python','7','tom',[bob,john,rose],'必修',75)
python_course.show_info()

java_course = Course('java','9','leo',[bob,john,rose],'必修',70)
java_course.show_info()

marry = Student('mary',17,False,1219)
marry.show_info()
python_course.add_student(marry)
marry.show_info()

python_course.show_info()

python_course.remove_student(rose)
python_course.show_info()

print(Course.courses)
print(Course.show_courseList())