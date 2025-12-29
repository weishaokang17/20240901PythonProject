'''

for循环

range()函数可以用来创建一个数字序列，
常与for循环结合使用来重复执行代码块指定的次数

例如：
for i in range(1,101):
    sum += i

'''

for i in range(10):
    print('第 %d次打印 %s' %(i,'Hello Python'))

print('==========================================')

# 上面的 i就是一个变量名，随便起，如下所示，起名叫 a也一样正常输出
for a in range(10):
    print('第 %d次打印 %s' %(a,'Hello Python'))

print('============================================')

for i in range(1,101):
    print('第 %i次打印 %s'%(i,'Hello world'))


print('~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')

# 高斯求和
result = 0
for i in range(1,101):
    result += i

print('%d到%d的所有整数的和是%d'%(1,100,result))

print('============================================')

# 1! + 2! +3! +...+ n!  求 1 到 n之间的所有整数的阶乘的和
n = input('请输入 n的值: ')
if not n.isdigit():
    print('n的值必须是整数')
elif int(n) <= 0 :
    print('n的值必须大于 0')
else:
    result = 0
    for i in range(1,int(n)+1):
        tempResult = 1
        for j in range(1,i+1):
            tempResult = tempResult * j
        result += tempResult

print('%d到 %d之间的所有整数的阶乘的和是%d'%(1,int(n),result))


print('============================================')

# 1! + 2! +3! +...+ n!  求 1 到 n之间的所有整数的阶乘的和   用 while 循环实现
num = input('请输入 num 的值: ')


result = 0
if not num.isdigit():
    print('num的值输入有误，必须输入整数')
elif int(num) <= 0 :
    print('num 的值输入有误，必须输入大于 0 的整数')
else:
    i = 1
    while i<=int(num):
        if i==1:
            result = result +1
        else:
            j = 1
            tempResult = 1
            while j <= i:
                tempResult = tempResult * j
                j = j+1
            result = result + tempResult
        i+=1

print('%d到%d之间的所有整数的阶乘的和是%d'%(1,int(num),result))













