
'''
Tuple（元组）

 元组 表示多个元素组成的序列
- 用于存储 一组 信息，数据 之间使用 , 分隔
- 元组用 () 定义
- 元组内的元素不能修改，这一点需要注意，和列表等其他类型明显不同
'''


tuple1 = (1, 2, 3, True, 'Hello python')

print(tuple1) # (1, 2, 3, True, 'Hello python')
print(type(tuple1)) # <class 'tuple'>

# 元组里面如果只存放一个元素，那么，此时，外面的小括号等于形同虚设
tuple2 = ('美国加油，干死中国')
tuple3 = (2.5)

print(tuple2) # 输出  美国加油，干死中国
print(tuple3) # 输出  2.5

print(type(tuple2)) # 输出  <class 'str'>
print(type(tuple3)) # 输出  <class 'float'>

# 如果就是想定义只存放一个元素的元组，此时，元素后面应该加个逗号,
tuple2 = (2,)
tuple3 = ('美国加油，干死中国',)

print(tuple2) # (2,)
print(tuple3) # ('美国加油，干死中国',)

print(type(tuple2)) # <class 'tuple'>
print(type(tuple3)) # <class 'tuple'>
# 下面这两行，可以看到，tuple2 和 tuple3 的长度 都是 1
print(len(tuple2)) # 输出 1
print(len(tuple3)) # 输出 1

print(len(tuple1)) # 输出 5


print()
print('*' * 200)
print()


# tuple() 方法    把括号内的内容，转换成一个元组

t1 = tuple() #创建一个空的元组

print(t1) # 输出 ()
print(type(t1))  # 输出 <class 'tuple'>
print(len(t1)) # 输出 0

t2 = tuple('hello') # str --> tuple 将 hello 这个str，转换成一个元组

print(t2) # 输出 ('h', 'e', 'l', 'l', 'o')
print(type(t2)) #   输出 <class 'tuple'>
print(len(t2)) # 输出 5
print(t2[1]) # 输出 e ，因为 ('h', 'e', 'l', 'l', 'o')，下标从 0 开始，下标是 1 的元素就是 'e'


t3 = tuple([6.7,True,'美国干死中国',-9]) # list --> tuple
print(t3) # 输出 (6.7, True, '美国干死中国', -9)
print(type(t3)) # 输出 <class 'tuple'>
print(len(t3)) # 输出 4
print(t3[2]) # 输出  美国干死中国

list1 = list(t3) # tuple --> list
print(list1) # 输出 [6.7, True, '美国干死中国', -9]
print(type(list1)) # 输出 <class 'list'>
print(len(list1)) # 输出 4


str1 = str(t3) # str() 是把其他类型转换成 str类型的一个方法

print(str1)  # 输出  (6.7, True, '美国干死中国', -9)    此时str1实际是 '(6.7, True, '美国干死中国', -9)'
print(type(str1))  # 输出 <class 'str'>
print(len(str1)) # 输出  25
print(str1[6]) # 输出 T    因为str1实际是 '(6.7, True, '美国干死中国', -9)'，那么下标从 0 开始，下标是 6 的，就是 T



