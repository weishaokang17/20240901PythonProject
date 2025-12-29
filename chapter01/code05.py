# input()的使用

a = input()

print("输入的内容是:%s" %(a))

print("输入的内容是",a,sep=": ")


print("输入的内容是",a,sep=": ",end="\n\n\n")


# -------------------------------------------------------------

# 任务1
name = input("请输入你的名字:")
'''
可以看到， name这个变量，是把 手动输入的内容定义为变量了，没有把input方法里面的所有内容定义为变量.
例如输入的内容是musk ,那么最终是把musk作为name的值了，而不是把 请输入你的名字:musk 整个作为name的值
'''

print("我的名字是",name,sep=":",end="\n\n")

# -------------------------------------------------------------

# 任务2

age = input("请输入你的年龄，是多少岁:")
year=2024

'''
birthYear= year - age   注意，这一行会报错，因为 age是字符串，year是int类型，字符串和int类型相加减，出现了错误

print("你出生的年份是",birthYear,sep=":",end="\n\n")
'''

#输出age和year这两个变量的类型，可以发现  age是字符串类型，year是int类型
print(type(age))
print(type(year))

age=int(age)  #通过这个方法，可以把原本是字符串类型的age,变成int类型

print(type(age))  #可以发现，现在，age变成int类型了


birthYear= year - age
print("你出生的年份是:%d" %(birthYear),end="\n\n")





age02 = input("请输入你的年龄:")
year02 = 2024

birthYear02 = year02 - int(age02)

print("你出生于%d年"%(birthYear02))



