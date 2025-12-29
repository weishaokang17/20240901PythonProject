# 成员运算符  参见 pictures 这个目录下面的 图片7

print('12' in '1234') # 输出 True
print('hi' not in 'hello') # 输出 True

# print(True in False) # 这一行报错

print(3 in (1,2,3))# 输出 True
print(3 not in (1,2,3))# 输出 False

print("------------------------------------------")

#身份运算符  参见 pictures 这个目录下面的 图片8
a = 99
b = 99
c = 98
print(a is b)# 输出 True
print(a is c)# 输出 False
print(a is not c)# 输出 True


#各种运算符的优先级 参见 pictures 这个目录下面的 图片9