# m行 n列 矩阵 *

m = int(input('输入打印*的行数: '))
n = int(input('输入打印*的列数: '))

for i in range(1,m+1):
    for j in range(1,n+1):
        print('*',end='')
    print('\n',end='') # 如果是 print('\n')  因为 print()方法里面默认的 end会换行，所以print('\n') 其实是打印了两个空行


print('====================')

for i in range(m):
    print('*' * n)


print('====================')

'''
打印出m行的字符三角形
'''
m = int(input('输入打印*的行数: '))

for i in range(1,m+1):
    print(' '*(m-i),'*' * (2 * i - 1))


print('++++++++++++++++++++++++++++++')


'''
一只小猴买了若干个桃子。
第一天他刚好吃了这些桃子的一半，又贪嘴多吃了一个；
第二天他也刚好吃了剩余桃子的一半，贪嘴多吃了一个；
第三天他又刚好吃了剩下的桃子的一半，并贪嘴多吃了一个。
第四天起来一看，发现桃子只剩下一个了。
请问小猴买了几个桃子？

'''

'''穷举法'''

peach = 1
while True:
    dayOne = peach / 2 - 1
    dayTwo = dayOne / 2 - 1
    dayThree = dayTwo / 2 - 1
    if dayThree == 1:
        break
    peach += 1

print('小猴总共买了%d个桃子'%peach)



