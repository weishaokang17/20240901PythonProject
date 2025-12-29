'''
列表的操作
1. 加法
2. 乘法
3. 成员运算
4. 内置函数
5. 遍历
6.
'''

list2 = [0,2,True,4.79,'hello python']
list3 = list('12345678')

list4 = list2+list3

print(list4) # 列表的加法，就是相加的两个列表，组合到一起的一个新列表
# 输出  [0, 2, True, 4.79, 'hello python', '1', '2', '3', '4', '5', '6', '7', '8']


print(list2 * 3)# 列表的乘法，例如乘以整数 n，得到的新列表，就是原来的列表里面的各元素数量，都扩大至 n倍
# 输出 [0, 2, True, 4.79, 'hello python', 0, 2, True, 4.79, 'hello python', 0, 2, True, 4.79, 'hello python']


# 列表的成员运算
print('1' not in list2) # True
print('2' not in list3) # False
print(2 in [1,2,'3','5']) # True

print([1,2,3,4] < [2,0]) #输出 True，此时比较时，先比较各自列表的第一个元素谁大谁小，如果一样，再比较各自列表的第二个元素

# 内置函数
print(len(list2)) #输出 5  len就是 length 的缩写，len()方法就是输出列表的长度
print(max(list3)) #输出 8  max()这个方法就是输出列表中最大的那个元素，
# 虽然 list3里面的元素是['1', '2', '3', '4', '5', '6', '7', '8']全都是字符串，而非数字
# 但依然可以比较大小

print(min(list3)) #输出 1  min()这个方法就是输出列表中最小的那个元素，
# 虽然 list3里面的元素是['1', '2', '3', '4', '5', '6', '7', '8']全都是字符串，而非数字
# 但依然可以比较大小

del list3 # 这一行，是删除 list3 这个列表

# print(list3) # 输出 list3这一行会报错，因为前面 del list3 这一行已经删除了list3这个列表

print('='*100)

# 列表的遍历
print(list2) # [0, 2, True, 4.79, 'hello python']

for item in list2:
    print(item)

#带着索引的列表遍历
for i,j in enumerate(list2):
    print(i,j)

#下面这种，也可以带着索引遍历
for i in range(5):
    print(i,list2[i])


for i in range(len(list2)):
    print(i,list2[i])