
print("我是mia")

year = 2024

'''
print(year)
print('年，我要减肥')
'''

print(year,'年，我要减肥') # 这样就实现了 2024 与 年，我要减肥 放在同一行，中间默认会添加空格


print(year,"年，我要读100本书")

print(year,"年，我要去10个城市旅游")



'''
上面的问题: 2024 与后面的 年 中间多了个空格，造成这个的原因，按ctrl键点开print方法的源码就知道是什么原因了

def print(self, *args, sep=' ', end='\n', file=None)
'''


print(year,'年，我要减肥',sep="")  # 解决了上面这个问题
print(year,'年，我要读100本书', sep='')
print(year,'年，我要去10个城市旅游', sep='')

'''
打印空行
'''
print()

# print(end='*')

print(year,'年，我要减肥',sep="",end='\n\n')  # 两个输出行的中间想要一行的空行，直接在指定end是两个换行就行了
print(year,'年，我要读100本书', sep='',end='\n\n')
print(year,'年，我要去10个城市旅游', sep='',end='\n\n')