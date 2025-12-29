#   字符串
# 字符串就是 一串字符，是编程语言中表示文本的数据类型。
# 在 Python 中可以使用 一对双引号 " 或者 一对单引号 ' 定义一个字符串。
# 字符串是以单引号或者双引号括起来的任意文本，也可以是以三引号''' 或  """引起来的任意文本。
# 如果字符串跨行了，此时就要用 三引号 引注

s1 = 'hello world'
s2 = '''hello 
world'''

print(s1)
print(s2)

# 字符串属于序列，自然，可以用序列的通用的操作和方法
# 加法
print(s1 + ' American beat China')
# 乘法
print(s1 * 4)

s1 = 'helloworld'
#len()方法
print(len(s1)) # 输出10
#max()方法  min()方法
print(max(s1), min(s1)) # 输出 w d
print(ord('w')) #输出 119   说明 w的 ascii 码是 119
print(ord('d')) #输出 100   说明d的 ascii码是 100
#del()方法

#del s1
#print(s1)  del删除s1后，下面这行会报错

#成员运算符
print('s' in s1) # False
print('l' not in s1) # False
#比较大小
print('abcd' < 'abce') # True
print('cd' < 'abcd') # False  先比较第一个，第一个的 ascii码相同，再比较第二个

# 字符串的遍历

for i in s1:
    print(i)

print()

for i,value in enumerate(s1):
    print("索引下标：%d, 值：%s"%(i, value))

print()

for i in range(len(s1)):
    print("索引下标：%d, 值：%s"%(i, s1[i]))


#类型转换
#int类型转换为 str类型
x = 12
s = str(x)
print(s) # 12
print(type(s)) # <class 'str'>

#list类型转换成 str类型
list1 = [1,2,3,4]
s = str(list1)
print(s) # [1, 2, 3, 4]
print(type(s))  #<class 'str'>

#元组类型转换为 str类型
t1 = (1,2,3,4,5)
s = str(t1)
print(s) # (1, 2, 3, 4, 5)
print(type(s))  # <class 'str'>


print()
print("="*200)
print()

print(s1)
s1 = 'hello world  '
print(s1.islower()) # True    是否全都是小写
print(s1.isupper()) # False   是否全都是大写
s1 = 'hello world,American beat China'
print(s1.islower()) # False
print(s1.isupper()) # False

print(s1.count('o')) # 2   s1里面有多个个‘o’

s1 = s1 + "    "
print(s1)
print(s1.strip()) # 去掉了字符串最后面的空格

l2 = s1.split(' ')  # 以s1里面的空格作为分割符，拆分成一个集合
print(l2) # ['hello', 'world,American', 'beat', 'China', '', '', '', '']
print(type(l2))  # <class 'list'>

print(s1.find('o')) # 4  因为s1里面有两个字符 o，会优先输出索引下标排在前面的那个
print(s1.find('Q')) #-1  没有找到，输出 -1
print(s1.index('o')) # 4
# print(s1.index('Q')) # 这一行会报错，因为 s1这个字符串里面并不包含 ‘Q’ 这个字符
print(s1.find('o',5)) # 输出 7   这个方法是从索引 5 的地方开始往后查找字符‘o’

print('#$'.join(['111','222','333'])) # 输出 111#$222#$333     join()这个方法后面是列表，前面的内容，作为分隔符，把后面的列表与分隔符合并成字符串

#字符串的统计   统计数字的个数、字母的个数、符号的个数
s = input("输入一篇文章: ")
a,b,c=0,0,0
for i in s:
    if i.isdigit():
        a+=1
    elif i.isalpha(): #如果 i是个字母
        b+=1
    else:
        c+=1

print('文章中包含的数字个数是 %d,字母个数是 %d, 符号个数是%d'%(a,b,c))





