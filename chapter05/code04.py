'''
循环控制

continue

作用：跳过本次循环后面的剩余语句，然后继续下一次循环
注意：只能跳过距离最近的for或者while循环

'''

# 只打印奇数，偶数跳过
for i in range(1, 11):
    if not i % 2:
        continue
    print(i)

print('======================')

# 只打印偶数，奇数跳过
a = 0
while a<=10:
    a += 1
    if a % 2:
        continue
    print(a)




'''
以下 3 个地方的知识点，详见 obsidian 中的 Python 学习笔记
1. Python中while循环与else、elif用法
2. Python-for循环与条件语句组合使用
3. Python中pass的作用与用法详解
'''

