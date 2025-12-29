'''
逻辑运算符

注意：python里面的逻辑运算符就是and,or,not
即与、或、非，和其他语言有所不同，例如Java 就是& | !
python的逻辑运算符都是英语单词， 而且and , or自带短路功能，相当于Java里面的 && ||

and: 多个必须每一个都是True才是True
or: 多个只要有一个True就是True

参见 pictures 这个目录下面的 图片5
'''

# 与
print(True and True) # True
print(True and False) # False
print(True and False and True) # False


print(1 == 1 and True and 2 < 3) # True

a = 2
print(2 == a and True and a < 5)  # True

print('~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')

'''
以下这些， 当 有值 ，即不是空字符串时，也不是0时，会当成True来处理，

and 运算符会返回第一个假值，因为and自带短路功能，发现了假值以后，后面的就省略了不去判断了。如果全都是True，则返回最后一个是True的值

以'hello' and True 为例，因为'hello'会认为是True，后面的True也是True，所以返回True
再以 'True and 7'为例，因为前面是True，后面7也是True，全都是True，所以就返回最后一个是True的值，即7
再以 7 and '' and True 为例，因为前面7是True,再往后，空字符串是False，根据规则，返回第一个假值，所以就返回了空字符串

最后的几行，以 True and 'hi' 为例，因为True是True,所以就输出了hi
'''
print('hello' and True) # 输出的是True
print(4.5 and True) # 输出的是True
print(4.5 and True and 7) # 输出的是7
print(True and 7) # 输出的是7
print('--------------------------------')
print(' ' and True) # 输出的是True
print('' and True) # 输出的是空字符串
print(7 and '' and True) # 输出的是空字符串
print('hello' and False) # 输出的是False

print(True and 'hi') # 输出的是hi
print(True and 'hello') # 输出的是hello
print(True and 4.5) # 输出的是4.5
print(True and ' ') # 输出一个空格 ，但这里是看不出来的，因为换行了，效果是和什么都没输出是一样的
print(True and '') # 输出空字符串，但这里看不出来，效果是和什么都没输出是一样的

print('~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')

'''
之前的int类型转bool时说过，0是False，1是True
即0会认为是False，其他数字都是True
'''
print(0 and 1) # 0
print(0 and True) # 0
print(1 and True) # True
print(2 and 3) # 3 因为都是True,，就输出最后面的值
print(1 and 2 and 3) # 3

print('！！！！！！！！！！！！！！！！！！！！！！！！！！！！！')

'''
or  或者


or 运算符会返回第一个真值，因为or自带短路功能，发现了真值以后，后面的就省略了不去判断了。如果全都是False，则返回最后一个是False的值

以1 or 0 为例，因为1会认为是True，所以返回True
再以 '2024 or 2025 or 0'为例，因为前面2024是True，所以直接返回2024
再以 7 and '' and True 为例，因为前面7是True,再往后，空字符串是False，根据规则，返回第一个假值，所以就返回了空字符串
'''
print(True or False) # True
print(False or False or True)  # True

a = 10

print(a == 9 or a > 10) # False

print(1 or 0) # 1

print(2024 or 2025 or 0) # 前面两个都是True，此时输出2024

print(0 or 2025 or 2024) # 前面是False，然后就会去判断后面，后面2025是True,
# 就发生短路，不再判断后面的2024是True还是False了  就输出了2025

print("&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&")

print(0 or '') #前面的0 是False，就输出了后面的空字符串
print('' or 0) #前面的空字符串是False，后面0也是False，就输出了后面的0
print('' or False or 0) #前面的空字符串是False，中间是False，后面0也是False，就输出了后面的0
print(0 or '' or 888) # 前面的0是False，后面的空字符串还是False，就输出了后面的888

print(0 or 888 or '' ) # 前面的0是False,后面的888是True，就不再判断后面的
#空字符串是True还是False了，发生短路，直接输出 888

print("+++++++++++++++++++++++++++++++++++++++++++")

'''
非  not



'''
print(not True) #False

print(not False) #True

print(not 1) #False
print(not 0) #True
print(not 10) #False
print(not -2) #False
print(not '') # True


'''
逻辑运算符的优先级

not > and > or
'''

print(True and False and not False) # False
# 上面这一行 相当于 下面这行，但建议是，平时写成下面这种带括号的，方面可读
print(True and False and (not False)) # Flase
print(True or False and True or False) # True
# 上面这一行 相当于 下面这行，建议是，平时写成下面这种带括号的，方面可读
print(True or (False and True) or False)# True
