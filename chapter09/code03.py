'''
匿名函数

'''


def fun(a,b):
    return a + b


result = fun(7,9)

print(result)


# 匿名函数
f = lambda a,b: a+b
result = f(7,9)
print(result)


print()
print('+'*200)
print()


def fun1(a):
    b = []
    for i in range(len(a)):
        b.append(a[i]**2)
    return b

a = [1,2,3,4,5]
result = fun1(a)
print(result) # [1, 4, 9, 16, 25]

# map()函数  用来做映射
result = map(lambda x:x**2,a)
print(result)
print(list(result)) # [1, 4, 9, 16, 25]


# reduce()函数    用来累积

#需要导包
from functools import reduce

result = reduce(lambda x,h:x+h,a)
print(result) # 15   即列表 a中所有元素累加

result = reduce(lambda x,y:x*y,a)
print(result) # 120   即列表 a中所有元素相乘

result = reduce(lambda x,y:x*2,[1,2,3,4,5])
print(result) # 16

# fliter() 函数    用来过滤
b=[1,2,3,4,5,6,7,8,9,10]

# 过滤出来上面的 b这个列表中的偶数
result = filter(lambda x:x%2==0,b)
print(result)
print(list(result))


result = filter(lambda x:not x%2,b) # 因为 0在 pytohn 中是 false，不用 ==0，直接前面加 not，就是过滤出所有偶数。如果去掉 not,其他数字是 True，对 2 取余是 1，那就是过滤出所有奇数
print(list(result))

def make_multiplier(n):
    return lambda x: x * n

double = make_multiplier(2)
triple = make_multiplier(3)

print(double(5))  # 输出: 10
print(triple(5))  # 输出: 15





b = 3 + 1, "3 > 2",print('AAA') if 1 > 2 else print("BBB"),2 + 2
print (b)


