'''
算术运算符

参考pictures下面的 图片1和图片2
'''
a = 10
b = 3

print(a+b) # 13
print(a + 21) # 31
print(a-b) # 7
print(b - 7) # -4
print(b - 17.7) #-14.7
print(a*b) # 30
print(a * 7) # 70
print(b * -7) # -21
print(b * -7.89) # -23.669999999999998

print(a/b)  # 3.3333333333333335

print(a//b) # 整除

print(47 // 8) # 5
print(50 // 8) # 6

print(a % b) # 取余  1
print(47 % 8) # 取余 7
print(50 % 8) # 取余 2

print(a ** b) # a 的 b 次幂

print(2 ** 4) # 16


c = 2 + 4 * 64 / 2 ** 3  #先算2的3次方，再算 4 * 64 ，再算 4 * 64 除以 2的3次方，最后再加2
print(c)

# 为了方便理解，很多时候，仍然是适当地去
# 加上小括号，这样先算哪个，后算哪个，更一目了然
c = 2 + 4 * 64 / (2 ** 3)


print("-------------------------")
'''
赋值运算符
参考pictures下面的 图片3
'''
h = 4
h += 5
print(h)

h -= 3
print(h)

h *= 2
print(h)

h /= 3
print(h)

i = 20
i //= 3
print(i) # 6

j = 20
j %= 3
print(j) # 2

j **= 5
print(j) # 32

'''
python里面，没有 ++ 和 --
比如 i++  ++i  i--  --i这种，在python里面没有这种写法
'''

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")


'''
比较运算符
参考pictures下面的 图片4
'''
print( 3 != 3)
print( 3 == 3)
print( 3 == 4)
print( 3 >= 2)
print( 3 <= 3)
print( 3 <= 3)
print( 3.0 == 3) # True
print( True == False) # False
print( 'hello' < 'hi') # True  因为比较字符串大小时，是比较ascii码的值的大小，是先比较第一个，第一个相同就比较第二个，这样依此类推 i在e的后面，
# 所以hi大于hello
print( 'hello' < 'hell') # False

a = ord('h') #获取a的ascii码
print(a) # 104
b = ord('e') #获取e的ascii码
print(b) # 101
print(type(a)) # <class 'int'>

 # print(ord('he')) 运行时报错，ord()这个方法，应该是只支持单个字符

# print(4 < 'hi') # 报错，int和 str不能用比较运算符号来比较
print(4 < True) #False 因为True的int值是1 这个前面提到过

print("###################################")
print(1<2<3) # True
print(1<2 and 2<3) # True 这一行和上面一行的意思一模一样

print('y'<'x' == False) #False
print('y'<'x' and 'x' == False) #False  这一行和上面一行的意思一模一样