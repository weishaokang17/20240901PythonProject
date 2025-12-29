'''
关于元组

序列的通用操作

'''

t1 = (1, 2, 3, True, 'Hello python','美国干死中国',7.14)

#索引
print(t1[1]) # 输出 2

print(t1[-2]) # 输出 美国干死中国

#切片
print(t1[::-1]) # 输出   (7.14, '美国干死中国', 'Hello python', True, 3, 2, 1)

#len()   max()   min()
print(len(t1)) #输出 7




t2 = (1, -9, 3, True, 'Hello')
# print(max(t2)) 这一行会报错，用 max()方法取出元组里面的最大的那个元素时，但里面数据类型比较乱，str类型和int类型等，不好比较大小

l1 = list(t2)
# print(max(l1))  这一行也会报错，用 max()方法取出列表里面的最大的那个元素时，但里面数据类型比较乱，str类型和int类型等，不好比较大小

t3 = (4,-7.5,19,20,97.4)

print(max(t3)) #输出 97.4
print(min(t3)) #输出 -7.5

#del

del t3

# print(t3) 这一行会报错，因为前面 del t3已经删除了t3 这个元组

#元组的加法
t4 = ('美国干死中国',-7.5,19,20,97.4)

t5 = t2 + t4
print(t5) # 输出  (1, -9, 3, True, 'Hello', '美国干死中国', -7.5, 19, 20, 97.4)

#元组的乘法
print(t4 * 3)   # 输出 ('美国干死中国', -7.5, 19, 20, 97.4, '美国干死中国', -7.5, 19, 20, 97.4, '美国干死中国', -7.5, 19, 20, 97.4)

# 成员运算符
print(True in t2) # 输出 True
print('美国干死中国' in t2) # 输出 False
print('美国干死中国' in t4) # 输出 True
print(97.4 not in t4) # 输出 False


print('=='*200)

# 元组内的元素，不能修改，具体指：元组内，不能更改某一下标的元素的值，不能删除某个元素，不能新增新的元素

list4 = list(t4)
print(list4)
list4[2] = 24
print(list4)

# t4[1] = 17 #这一行执行会报错，说明元组内的元素，不能更改
print(t4)

# count()方法，检查出该元组内，含有某元素的个数
# a = t4.count() # 这一行会报错
# print(a)

print(t4.count('美国干死中国')) # 输出 1
print(t4.count('美国加油，干死中国')) # 输出 0

# index()方法，访问元组中，具体某个元素所在的下标位置，如果该元组内有多个这个元素，返回最左边的第一个下标；如果该元组中没有这个元素，会报错
print(t4.index('美国干死中国')) # 输出 0
print(t4.index(97.4)) # 输出 4
# print(t4.index(0.4)) # 这一行会报错，因为 t4 这个元组中，不存在 0.4这个元素
print(t4[2])

print()
print('+'*200)
print()


# 元组的遍历

for item in t4:
    print(item)

for index,value in enumerate(t4):
    print("下标是:%d,值是:%s"%(index,value))

for i in range(len(t4)):
    print('下标是 %d --- 值是: %s'%(i,t4[i]))
