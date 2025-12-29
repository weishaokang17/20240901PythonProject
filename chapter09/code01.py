

# f() 这一行会报错，因为这里 Python 解释器调用 f 这个函数，但根本没找到这个函数,也就是说，调用函数，必须写到定义函数的后面

# 定义一个名字是 f，没有入参和出参的函数
def f():
    print('美国加油，干死中国')


# 调用 f 这个函数
f()





def sum_1():
    a = 5
    b = 7
    print(a+b)

sum_1()



def sum_2(a):
    b = 7
    print(a+b)

sum_2(9)


def sum_3(a,b):
    print(a+b)

sum_3(9,0.8)


def sum_4(a,b):
    return a+b

result = sum_4(9.07,0.8)
print(result)



len('hello python')