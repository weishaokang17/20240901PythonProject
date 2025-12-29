


# 默认参数，也叫缺省参数

# 求 数字 a的 b次方，如果 b不传值，那么默认 b的值是 2
def power(a,b=2):
    return a**b


a = power(2,3)
b = power(3,2)
c = power(4,3)
d = power(5)

print(a,b,c,d)


'''
事实上，很多 Python 解释器里面自带的函数，都有缺省参数
'''
x = int('16')
print(x) # 输出 16
x = int('16',8)
print(x) # 输出 14

'''
上面的意思是：
‘16’ 这个字符串，把他当做 10进制的 ‘16’，转换为 10进制的数字，得出是 16
‘16’ 这个字符串，把他当做 8进制的‘16’，转换为 10进制的数字，得出是 14
即默认是当做 10进制了
'''


def userInfos(name,age,gender):
    return '大家好，我叫%s，我的年龄是 %d岁，我的性别是 %s' %(name,age,gender)

me = userInfos('celtics',24,'男')
print(me)

# 如果不想按照函数定义的入参顺序来传参，那么需要在入参前面，加上参数的键的名字
me = userInfos(age=27,name='boston celtics',gender='男')
print(me)

# me = userInfos(name='USA beat China',17,'男') # 如果既有关键字参数又有位置参数，关键字参数必须放在位置参数之后（否则语法错误），例如这一行编译就报错



def userInfos2(name,age=27,gender='女'):
    return '大家好，我叫%s，我的年龄是 %d岁，我的性别是 %s'%(name,age,gender)

she = userInfos2('lucy')
print(she)

he = userInfos2('Gerry',28,'男')
print(he)

# 如果年龄是默认的 27岁，但是，性别不是默认的女 ，该如何调用？

# he = userInfos2('Kevin','男') 这一行会报错
he = userInfos2('Kevin',gender='男')
print(he)


# 定义参数时，有默认值的参数必须放在没有默认值的参数之后（否则语法错误），例如下面这个函数，编译就会报错
'''
def userInfos3(age=27,gender='女',name):
    return '大家好，我叫%s，我的年龄是 %d岁，我的性别是 %s'%(name,age,gender)
'''


print()
print('+'*200)
print()


'''
可变参数的函数
'''

#下面的 args，这个名字随便写，只不过通常写为 args
def total(*args):
    print(args)
    result = 0
    for i in args:
        result += i
    return result

result = total(1,2,3,4,5)
print(result) # 15

result = total(1,2,3,4,5,6,7,8,9,10)
print(result) # 55

a = [2,4,6,8,10]
result = total(*a)
print(result) # 30


# 可变参数，接收字典

# 下面的 kwargs，这个名字随便写，只不过通常写为 kwargs。  kw 是 keyword的缩写。
# 和上面的*args的区别是：上面时一个*，这里是两个*，args和 kwargs这两个名字都是随便起的，
def f(**kwargs):
    for k,v in kwargs.items():
        print(k,v,sep=':',end=' ; ')

f(name='lucy',age=27,job='python developer')

print()
d = {'name':'美国','job':'干死中国'}
f(**d)

