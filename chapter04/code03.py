
'''
practice 1:
定义一个整数变量 age，编写代码判断年龄是否正确
要求人的年龄在 0-120 之间

'''

age = input('请输入年龄: ')
if not age.isdigit():
    print("请输入数字")
else:
    age = int(age)
    if age >= 0 and age <= 120:
        print("年龄输入正确")
    else:
        print("年龄输入错误")


print('=================================================================')


'''
practice 2:
定义两个整数变量 python_score、c_score，编写代码判断成绩
要求只要有一门成绩 >= 60 分就算合格
'''

python_score = input('请输入 Python 分数: ')
c_score = input('请输入 C语言 分数: ')

if not python_score.isdigit():
    print("python分数输入错误")
elif not c_score.isdigit():
    print('C语言输入错误')
else:
    python_score = int(python_score)
    c_score = int(c_score)
    if python_score >= 60 or c_score >= 60:
        print('成绩合格')
    else:
        print('成绩不合格')




print('------------------------------------------------------')

'''
practice 3:

输入一个年份（大于 1582 的整数 ），判断这一年是否是闰年，如果是输出 是闰年，否则输出 不是闰年。

普通闰年的年份是4的倍数，且不是100的倍数；世纪闰年的年份必须是400的倍数
'''

year = input('请输入年份: ')
if not year.isdigit():
    print('输入年份有误')
else:
    year = int(year)
    if year < 1582:
        print('输入年份有误')
    # elif year % 100 !=0 and year  % 4 ==0:
    elif year % 100 and not year % 4:
        print(year,'年是闰年')
    elif not year % 100 and not year % 400: # 如果能被 100 整除，说明是世纪年，且又能被400整除，那就是闰年
        print('%d年是闰年' %year)
    else:
        print('%d年不是闰年'%year)
