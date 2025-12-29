# 1 转换为int类
#  1.1 str类型转int

s1 = '2017'
s2 = '100017'
s3 = '2024'
s4 = '2024-a'
s5 = '2024.7'

print(s1)
print(type(s1))
s1 = int(s1)
print(type(s1))
# s5 = int(s5) # 这一行会报错，str 类型里面必须是纯数字
# print(s5)

# s5 = int(s4) 这一行会报错，转换失败了

print("=====================================")

# 1.2 float类型转int   float转int，直接去掉小数点后面所有内容，不是四舍五入
f1 = 3.14
f2 = 10.24
f3 = 28.94

print(f1)
print(type(f1))
f1 = int(f1)
print(f1) # 3

print(f2)
print(type(f2))
f2 = int(f2)
print(f2) # 10

print(f3)
print(type(f3))
f3 = int(f3)
print(f3) # 28
print(type(f3))

print("=====================================")
# 1.3 bool类型转int
t1,t2 = True,False
print(t1,t2)
print(type(t1))
print(type(t2))

t1 = int(t1)
t2 = int(t2)
print(type(t1))
print(type(t2))
print(t1) # 1   计算机里面，通常1表示true, 0表示false
print(t2) # 0




# int() 这个函数，其实是int(x, [基数] )，x表示是谁要转换成int类型，里面的基数表示，x这个数字是多少进制，默认不写时，就是10
# 注意，这里是说，把 x 当做一个[基数]进制的数字，然后转换成 10进制的 int 类型。
print('~~~~~~~~~~~~~~~~~~~~~~~~~~')
s9 = '29'
print(int(s9))

s10 = '111'
print(int(s10)) # 111
print(int(s10,2)) # 7   因为2进制里面的111，转换为10进制，值就是7

s11 = '7BF'
print(type(s11))
print(int(s11,16)) # 1978    16进制里面 A~F依次是10~15   这个是说字符串7BA转成16进制就是 1978


print(';'*200)


print('~~~~~~~~~~~~~~~~~~~~~~~~~~')

# 2 转换为float类型
  #  2.1 str类型转float
s1 = '2024'
s2 = '-1008'
s3 = '97.7774'

s1 = float(s1)
s2 = float(s2)
s3 = float(s3)

print(type(s1))
print(type(s2))
print(type(s3))

print(s1) # 2024.0
print(s2) # -1008.0
print(s3) # 97.7774

s4 = 'hello,224'
# print(float(s4)) 这一行会报错

print("~~~~~~~~~~~~~~~~~~~~~~~~~~")
  # 2.2 int类型转float
i1 = 2007
i2 = -990
f1 = float(i1)
f2 = float(i2)

print(type(f1))
print(type(f2))

print(f1)
print(f2)

print("··································")
  # 2.3 bool类型转float
t1= True
t2 = False
t1 = float(t1)
t2 = float(t2)
print(t1) # 1.0
print(t2) # 0.0
print(";;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;")

# 3 转换为bool类型
#  3.1 str类型转bool，只有当str是空字符串的时候，转bool类型才为False
s1 = 'hello,python'
s2 = '你好'
s3 = '2024'

print(bool(s1)) # True
print(bool(s2)) # True
print(bool(s3)) # True

s4 = " "
print(bool(s4)) # True
s4 = ''
print(bool(s4)) # False
print("==================================")
#  3.2 int类型转bool  除了0转bool类型，值是False，其他int类型转bool都是True
i1 = 2023
i2 = -990
i3 = 0
i4 = 1
i5 =2
print(bool(i1)) # True
print(bool(i2)) # True
print(bool(i3)) # False
print(bool(i4)) # True
print(bool(i5)) # True

print("！！！！！！！！！！！！！！！！！！！！！！！！！")
#  3.1 float类型转bool，除了0.0,0.00,0.000 等值为0的float转bool时值为False,其他bool类型转bool值都是True
f1 = 20.45
f2 = 3.14
f3 = -20.4
f4 = 1.0
f5 = 0.0
f6 = -2.0
f7 = 0.2
f8 = 0.00
print(bool(f1)) # True
print(bool(f2)) # True
print(bool(f3)) # True
print(bool(f4)) # True
print(bool(f5)) # False
print(bool(f6)) # True
print(bool(f7)) # True
print(bool(f8)) # False

print("=====================================")
# 4 转换为str 类型
#  4.1 int类型转str  这个很简单，就相当于在原来数字的基础上，左右加上了引号
i1 = 5
i1 = str(i1)
print(type(i1)) # <class 'str'>
i2 = 70
print(type(str(i2))) # <class 'str'>
print(type(str(70))) # <class 'str'>


#  4.2 float类型转str 这个很简单，就相当于在原来数字的基础上，左右加上了引号
f1 = 3.14
f2 = 13.14
f3 = -20.997
print(type(str(f1))) # <class 'str'>
print(type(str(f2))) # <class 'str'>
print(type(str(f3))) # <class 'str'>
print(type(str(4.79))) # <class 'str'>




#  4.3 bool类型转str  这个很简单，就相当于在原来True或者False的基础上，左右加上了引号

t1 = True
t2 = False
print(str(t1))
print(str(t2))
print(type(str(t1))) # <class 'str'>
print(type(str(t2))) # <class 'str'>





