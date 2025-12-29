

# 单分支选择结构
weather = '下雨'

if weather == '下雨':
    print('带伞')

age = 64
if age < 65:
    print("不是老年人")


if age >= 65:
    print("是老年人")

age = input('输入年龄: ')
age = int(age)

if age < 18:
    print("是未成年人")



print('===============================================================================')

#双分支选择结构
weather = '晴天'

if weather == '下雨':
    print('出门要带伞')
    print(1179)
else:
    print("不需要带伞")

score = int(input('请输入分数:'))

if score < 60:
    print("不及格")
else:
    print('及格了')


print('~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')

## 多分支选择结构

score = float(input('请输入考试得分:'))

if score <= 100 and score >= 90:
    print("成绩优秀")
elif score >= 80 and score <=90: #细品一下，其实这一行简单一点，写成 elif score >= 80:
    print('成绩良好')
elif score >= 60:
    print('成绩及格')
elif score <60 and score>=0:
    print("成绩不及格")
else:
    print('输入分数有误')


if score<=100 and score>=90:
    print('成绩优秀')
if score>=80 and score<90:
    print('成绩良好')
if score<80 and score>=60:
    print('成绩及格')
if score<60 and score>=0:
    print('成绩不及格')
if score<0 or score>100:
    print('成绩有误')

# 如果不用 if elif else 这种，而是全都用if，那么，通过debug可以看到，每一个if条件，都需要判断一遍
# 即使前面的if判断条件已经满足了，但后面的每一个if条件，也要逐个判断下


print('+++++++++++++++++++++++++++++++++++++++++++++')
## 嵌套的选择结构

if score >= 90 and score <=100:
    print("A等")
else:
    if score >= 80:
        print('B等')
    else:
        if score >= 60:
            print('C等')
        else:
            print('D等')


print('==============================================')

'''
bmi计算 
bmi=体重(kg)/(身高*身高(米)) 
标准：
bmi<18.5 过瘦 
18.5-23.9 正常 
>23.9 过胖

'''
weight = float(input('请输入体重，单位公斤: '))
height = float(input('请输入身高，单位米: '))

bmi = weight/(height*height)
if bmi < 18.5:
    print("你多吃点吧，太瘦了")
elif bmi >= 18.5 and bmi <= 23.9:
    print("你不胖不瘦，身材适中")
else:
    print("你太胖了，要减肥")


print('&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&')

'''
日期判断
需求：
从控制台输入一个数字，
如果是1则输出星期一，
2则输出星期二，
依次类推
'''

week = int(input('请输入星期几：'))

if week == 1:
    print('星期一')
elif week == 2:
    print('星期二')
elif week == 3:
    print('星期三')
elif week == 4:
    print('星期四')
elif week == 5:
    print('星期五')
elif week == 6:
    print('星期六')
elif week == 7:
    print('星期天')
else:
    print('输入有误')
