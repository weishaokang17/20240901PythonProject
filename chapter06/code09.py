'''
集合：

不允许有重复元素，如果添加重复元素，则会自动过滤，可以进行交集、并集的运算。

是一种无序且无重复元素的数据结构，因为无序，所以不能使用索引

与dict类似，是一组key的集合(不存储value)，即类似于只存储 dict的 key



'''


# 创建一个集合

s1 = {1,2,'hello',-5.7,True}

print(s1) # {1, 2, -5.7, 'hello'}
print(type(s1)) # <class 'set'>

s2 = {-0.9,False,2,4,'美国加油，干死中国',4,2} #定义这个集合时有重复元素，但实际会把重复元素过滤掉
print(s2) # {-0.9, False, 2, '美国加油，干死中国', 4}

#定义一个空集合
s3 = set()
# 注意，定义空集合，不能用 s3 = {},这样，是定义一个空的字典
s4 = {}

print(type(s3)) # <class 'set'>
print(type(s4)) # <class 'dict'>



print()
print('+'*200)
print()

# set()方法，其他类型转换为集合类型

# 列表转换为集合  list-->set
s5 = set([1,2,5,9,-0.5,True])
print(s5,type(s5)) # {-0.5, 1, 2, 5, 9} <class 'set'>
s6 = set(['hello','美国加油，干死中国',2,7,9,2,7]) # 有重复元素的列表，在转换成集合时，会把重复元素只留一个
print(s6,type(s6)) # {2, 7, 9, '美国加油，干死中国', 'hello'} <class 'set'>

#  元组转换为集合   tuple --> set
t1 = (4,8,True,'hello',8)
s7 = set(t1)
print(s7,type(s7)) # {8, True, 4, 'hello'}  <class 'set'>

# str转换为集合

s8 = set('12327900')
print(s8,type(s8))  # {'1', '0', '2', '3', '7', '9'} <class 'set'>  可以看到，字符串转换成集合，里面重复的元素，也会只保留一个

# 字典转换为集合   dict --> set    会把字典中所有的 key，放到集合中
d1 = {'name':'xiaogang','age':19,'gender':False,'weight':55.5}
s9 = set(d1)
print(s9,type(s9)) # {'age', 'gender', 'weight', 'name'} <class 'set'>


print()
print('+'*200)
print()


# 成员运算符
print('1' in s8)  # True
print('2' not in s8) # False

#len
print(len(s8)) # 6
print(len(s9)) # 4

#min max
print(s8) # {'2', '7', '0', '1', '3', '9'}
print(min(s8)) # 0
print(max(s8)) # 9

# del
del s8

# print(s8) # 一行报错


print()
print('+'*200)
print()

# 集合的遍历
s10 = {'a','b',1,-7,-2.5,True,'f'}

#遍历时，没有输出 True，是因为 True和 1 的 ascii码一样，True被覆盖了，因为集合不能有相同元素
for x in s10:
    print(x)

# 集合不能使用索引
# print(s10[2])  这一行报错



# 常用的方法
s10.remove('a')
print(s10) # {1, 'f', 'b', -7, -2.5}
# update()方法，是指往原有的集合中，批量添加新元素
s10.update({'c','e',7,3.5,-20,False,'z'})
print(s10)# {False, 1, 3.5, 'f', 7, -20, 'b', 'c', 'e', 'z', -7, -2.5}

#add()方法
s11 = set()

s11.add(1)
print(s11) # {1}

s11.add('美国加油，干死中国')
print(s11) # {'美国加油，干死中国', 1}


print()
print('+'*200)
print()


#列表的交集和并集
s12 = {'美国加油，干死中国',False,-9.2}

print(s12 & s11) # {'美国加油，干死中国'}

s13 = s12 & s11
print(s13,type(s13)) # {'美国加油，干死中国'} <class 'set'>

s14 = s11 | s12
print(s14,type(s14))  # {False, 1, '美国加油，干死中国', -9.2}  <class 'set'>

print()
print('+'*200)
print()

# 练习
score = [90,92,80,75,90,75,70,80,80]
s15 = set(score)
print(s15) # {70, 75, 80, 90, 92}

d={} #定义一个空字典

for s in s15:
    d[s] = score.count(s)

for k,v in d.items():
    print('%d 分的学生人数是：%d' % (k,v))












