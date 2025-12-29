'''
字典  dict
dictionary（字典）

1. 字典同样可以用来 存储多个数据
通常用于存储 描述一个 物体 的相关信息
    和列表的区别：列表 是 有序 的对象集合，字典 是 无序 的对象集合
2. 字典用 {} 定义
字典使用 键值对 存储数据，键值对之间使用 , 分隔
  键 key 是索引
  值 value 是数据
  键 和 值 之间使用 : 分隔
  键必须是唯一的
  值 可以取任何数据类型，但 键 只能使用 字符串、数字或 元组
'''

xiaoming = {
    'name': 'xiaoming',
    'age': 22,
    'gender': True,
    'height': 175.4,
    'weight': 76.5,
}

d1 ={} #创建一个空字典
d2 = dict()#创建一个空字典
d3 = {'name':'清蒸鱼','taste':'delicious'}

print(xiaoming) # {'name': 'xiaoming', 'age': 22, 'gender': True, 'height': 175.4, 'weight': 76.5}
print(type(xiaoming))  # <class 'dict'>
print(d1) # {}
print(d2) # {}
print(d3) #  {'name': '清蒸鱼', 'taste': 'delicious'}

print(xiaoming['name'])
print(xiaoming['age'])
# get方法，也能获取某个键的value
print(xiaoming.get('age'))
print(xiaoming.get('name'))

print()
print('-'*200)
print()

xiaogang = {
    'name': 'xiaogang',
    'age': 24,
    'name': "Kevin"
}

print(xiaogang)  # {'name': 'Kevin', 'age': 24}     字典中的不同键值对的键，是可以重复的，这样的话，后面的键值对的值会把前面的值覆盖掉
# 新增键值对
xiaogang['height'] = 174.5
xiaogang['gender'] = True
print(xiaogang)  # {'name': 'Kevin', 'age': 24, 'height': 174.5, 'gender': True}

print(xiaogang['age']) # 24
#修改键值对
xiaogang['gender'] = False

print(xiaogang)  # {'name': 'Kevin', 'age': 24, 'height': 174.5, 'gender': False}

del xiaogang['age']  #删除其中一个键值对

print(xiaogang)  #{'name': 'Kevin', 'height': 174.5, 'gender': False}
#删除这个字典对象
# del xiaogang  # 这一行执行后，下面的xiaogang这个对象的地方，会报错，因为 xiaogang这个变量已经不存在了

#成员运算符   可以用来判断 当前的字典对象是否包含某个 key的键值对
print('age' in xiaogang) # False
print('gender' in xiaogang) # False
print('age' not in xiaogang) # True

xiaogang['name'] = 'xiaogang'
xiaogang['weight'] = 76.5

print()
#字典的遍历
for i in xiaogang:
    print(i, xiaogang[i])

print()

#以下这种方法也能实现遍历
for k,v in xiaogang.items():
    print(k, v)

#可能好奇，上面的xiaogang.items()具体是什么东西
print(xiaogang.items()) # dict_items([('name', 'xiaogang'), ('height', 174.5), ('gender', False), ('weight', 76.5)])
print(type(xiaogang.items())) # <class 'dict_items'>  字典对象的视图类型

print('*'*200)
#遍历 字典的 key
for k in xiaogang.keys():
    print(k)

print('*'*200)

#遍历字典的 value
for v in xiaogang.values():
    print(v)

print('*'*200)

#也可以这样遍历字典
for k in xiaogang.keys():
    print(k,':', xiaogang[k])



print('*'*200)
# 字典的常用方法
print(xiaogang) # {'name': 'xiaogang', 'height': 174.5, 'gender': False, 'weight': 76.5}

#pop()方法    删除字典中的某个键值对
xiaogang.pop('gender')
print(xiaogang) # {'name': 'xiaogang', 'height': 174.5, 'weight': 76.5}

# 复制一个新的字典对象
a = xiaogang.copy()
print(a) # {'name': 'xiaogang', 'height': 174.5, 'weight': 76.5}

# get()方法
print(xiaogang.get('weight')) # 76.5
# 上面的 get()方法和下面这行，作用其实一样
print(xiaogang['weight']) # 76.5

#update()方法  可以用来修改字典中的某一个键值对
a.update({'weight': 77.5})
print(xiaogang) # {'name': 'xiaogang', 'height': 174.5, 'weight': 76.5}
print(a)  # {'name': 'xiaogang', 'height': 174.5, 'weight': 77.5}

#上面的a.update({'weight': 77.5}) 等同于下面这行
a['weight'] = 78.5
print(a) # {'name': 'xiaogang', 'height': 174.5, 'weight': 78.5}

#popitem()方法，可以看出，字典执行这个方法后，会删除最后面的一个键值对
a.popitem()
print(a) # {'name': 'xiaogang', 'height': 174.5}
a.popitem() #
print(a) #  {'name': 'xiaogang'}

print('*'*200)
#clear()方法  把整个字典对象的所有键值对清空，变成空字典
print(xiaogang) # {'name': 'xiaogang', 'height': 174.5, 'weight': 76.5}
xiaogang.clear()
print(xiaogang)  # {}

