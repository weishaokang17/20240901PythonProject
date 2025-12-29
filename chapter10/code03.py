'''
常见的标准库
1. random

'''

import random


# 获取一个随机的小数   从 0 到 1 之间的一个随机小数
a = random.random()
print(a)

# 获取一个1～100内的随机整数，包括 1 和 100
b = random.randint(1,100)
print(b)


# 获取列表内随机的一个元素
list1 = ['celtics','美国加油，干死中国','python','java','C','C++','数字电路','模拟电路',5.7]

print(list1[random.randint(0,len(list1)-1)])


# 下面这个 choice 方法，随机从 list1里面选出一个元素 和上面的list1[random.randint(0,len(list1)-1)]，效果相同
a = random.choice(list1)
print(a)

# 下面这行代码，是随机从helloPython中取出一个字母
b = random.choice('helloPython')
print(b)


'''
生成一个四位的随机英文小写字母组合
'''

a = ord('a')
print(a) # 97
a = ord('z')
print(a) # 122

result = ''
for i in range(4):
    t = random.randint(97,122)
    result += chr(t)

print(result)

'''
生成一个六位的随机数字组合
'''
def get_smscode():
    result = ''
    for i in range(6):
        s = random.randint(0,9)
        result += str(s)
    return result

result = get_smscode()
print(result)



# shuffle 这个方法，会把列表里面的所有元素，全部随机重新排序
random.shuffle(list1)
print(list1)







