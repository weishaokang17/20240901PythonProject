'''
整数类型
'''

num = 100
num2 = 99

num3 = -24

print(num)
print(num2)
print(num3)

# 看下这几个变量的类型
print(type(num))
print(type(num3))



num4 = input("请输入一个数字: ")

print(type(num4))

num5 = num3 * int(num4)

print(num5)



'''
由整数部分和小数部分组成。
注意：运算可能有四舍五入的误差。
'''
f1 = 3.27
f2 = 4.09089734

print(type(f1))
print(type(f2))

print(f1 + f2) # 7.360897339999999 有误差

f3 = 0.1234
f4 = 0.2
print(f3 + f4) # 0.3234 这个没误差

f5 = 0.1

print(f4 + f5) #0.30000000000000004 有误差

f6 = round(f4 + f5,2) #表示f4+f5得到的这个数字，四舍五入，小数点后保留两位，
print(f6) # 发现输出的数字是0.3，小数点后没有保留两位，而是只保留了一位，这是因为，f4+f5得到的结果是 0.30，所以就小数点后只保留了一位

f6 = round(f3 + f4,2)
print(f6) # 实际的值是0.3234  因为保留小数点后两位，所以输出的值是0.32


print(round(f1 + f2,8)) #输出的是7.36089734，因为保留小数点后8位

# 导入数学库
import math

print(math.ceil(f1 + f2)) #向上取整  例如 7.000001最后得出结果也是8
print(math.floor(f1 + f2)) #向下取值，例如7.99999最后得出的结果也是7

# 如果是有整数，也有小数
num1 = 20
num2 = 2.7
print("num1 + num2 的值是: ",num1 +num2)
print(type(num1))  # <class 'int'>
print(type(num2))  # <class 'float'>
print(type(num1 + num2)) # 输出的是 <class 'float'>

'''
布尔 类型

布尔类型的变量只有True、False两种值。
作用：作为真假的判断。

在python中，能够解释为假的值有：
None、0、0.0、False、所有的空容器（空列表、空元组、空字典、空集合、空字符串）

'''

a = True
b = False
print(type(a)) # <class 'bool'>
print(type(b)) # <class 'bool'>

