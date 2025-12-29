'''
循环中的控制语句

break
continue
'''

'''
break的语法:

作用：退出循环 
注意：只能跳出距离最近的for或者while循环

在循环过程中，如果 某一个条件满足后，不 再希望 循环继续执行，可以使用 break 退出循环

'''

while True:
    print('Hello python')
    break

while True:
    password = input('请输入密码: ')
    if password == '美国加油,干死中国':
        break
    else:
        print('密码错误')


i = 1
while i<=10:
    if i % 3 == 0:
        break
    print('i此刻的值是:%d'%i)
    i+=1

print('==============================================')

for i in range(1,11):
    if i % 3 == 0:
        print(i)
        break #注释掉 break 这一行，会输出 3 6 9 不注释这一行，只会输出 3


'''
用 while 循环和 for 循环，分别实现，输入一个大于 1 的整数，输出这个整数是否是质数

质数的定义：质数（素数）是指一个大于 1 的自然数，且除了 1 和它本身以外，不能被其他自然数整除。
2是最小的质数
'''

print('==============================================')

num = input('请输入一个数字，用来判断是否是质数: ')

if not num.isdigit():
    print('请输入数字')
elif int(num) <= 1:
    print('输入数字必须大于 1')
else:
    num = int(num)
    for i in range(2,num):
        if num % i == 0:
            print('%d 这个数字不是质数'%num)
            break
    else:
        print('%d是质数' %num)


print('==============================================')

num = input('请输入一个数字，用来判断是否是质数: ')

if not num.isdigit():
    print('请输入数字')
elif int(num) <= 1:
    print('输入数字必须大于 1')
else:
    num = int(num)
    i = 2
    while i < num:
        # if num % i == 0:
        if not num % i:
            print('%d不是质数'%num)
            break
    else:
        print('%d是质数' %num)