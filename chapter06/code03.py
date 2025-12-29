'''
列表的常用方法


1. 注意 内置函数 和 方法，二者之间，是有区别的
   和当前这个 code03.py平级的code02.py这个文件，里面的len()、max()、min()等函数，都是内置函数。这些较为通用，即几乎任何 Python 类型，都能用这些内置函数
   方法，通常使用时是：  变量.方法名()   方法名，通常都是具体某个类型特有的，即只有这个类型的变量，才能调用这个方法

'''

list3 = list('12345678')

print(list3)
# 添加元素
list3.append('Hello')

print(list3) # ['1', '2', '3', '4', '5', '6', '7', '8', 'Hello']

#添加列表

list3.extend([19,-10,'Python'])

print(list3)  # ['1', '2', '3', '4', '5', '6', '7', '8', 'Hello', 19, -10, 'Python']

#插入元素

list3.insert(1,'American beat China')

print(list3)  # ['1', 'American beat China', '2', '3', '4', '5', '6', '7', '8', 'Hello', 19, -10, 'Python']


#根据索引来删除元素

list3.pop(-2)
print(list3) # ['1', 'American beat China', '2', '3', '4', '5', '6', '7', '8', 'Hello', 19, 'Python']

#根据元素删除
list3.remove('Hello')
print(list3)  # ['1', 'American beat China', '2', '3', '4', '5', '6', '7', '8', 19, 'Python']

list3.insert(1,'Hello')
list3.insert(7,'Hello')

print(list3)  # ['1', 'Hello', 'American beat China', '2', '3', '4', '5', 'Hello', '6', '7', '8', 19, 'Python']

list3.remove('Hello') # 当列表中有多个相同的元素时，此时用 remove 方法删除这个元素，会默认把索引最小的这个删除掉

print(list3) # ['1', 'American beat China', '2', '3', '4', '5', 'Hello', '6', '7', '8', 19, 'Python']


print()
print('+'*200)
print()


#清空整个列表
list3.clear()

print(list3)  # 输出 []    可以看到，经过了clear()方法，list3这个列表变成了空列表


list4 = list('12345678j9')
print(list4) # ['1', '2', '3', '4', '5', '6', '7', '8', 'j', '9']

list5 = list4.copy() # 复制一个列表，简言之，接收的列表，就是复制后得到的副本

print(list4) # ['1', '2', '3', '4', '5', '6', '7', '8', 'j', '9']
print(list5) # ['1', '2', '3', '4', '5', '6', '7', '8', 'j', '9']

#count()函数
# print(list5.count()) 这一行会报错
print(list5.count('8')) # 输出 1

list5.append('Hello')
list5.insert(2,'Hello')
print(list5) # 输出 ['1', '2', 'Hello', '3', '4', '5', '6', '7', '8', 'j', '9', 'Hello']
print(list5.count('Hello'))  # 输出 2 ，因为 list5里面有两个‘Hello’

#index()函数  获取该列表中，某个元素所在的下标索引是什么，当这个元素不存在时，返回下标是 -1 ；当这个元素存在多个时，返回索引最小的那个下标
print(list5.index('j'))  # 9
print(list5.index('Hello'))  # 2

#reverse()函数，将列表反转
list5.reverse()
print(list5) # ['Hello', '9', 'j', '8', '7', '6', '5', '4', '3', 'Hello', '2', '1']



print()
print('-'*200)
print()


'''
计算若干个人的平均年龄
'''
ages = [10,20,57,23,17,14,19]

total = 0
for age in ages:
    total += age

print('平均年龄是: %f 岁' %(total/len(ages))) # 平均年龄是: 22.857143 岁

print('平均年龄是: %f 岁' %(sum(ages)/len(ages))) # 平均年龄是: 22.857143 岁
