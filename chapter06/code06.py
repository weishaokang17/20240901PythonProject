'''
range()函数的用法
1. 这个是个内置函数，意味着好多 python 数据类型都能用这个方法

2. range(start,end,[step=1])，生成一个等差序列[start, end)

原型：range([start, ]stop[, step])
- range(stop)
- range(start, stop)
- range(start, stop, step)
功能：生成列表
参数：
start：表示列表起始值，包含， 默认为0
stop：表示列表结束值，但是不包含
step：步长， 默认为1


3. range一般用于for-in循环遍历

'''


print(list(range(10))) # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(list(range(1,10))) # [1, 2, 3, 4, 5, 6, 7, 8, 9]
print(list(range(1,10,2))) #[1, 3, 5, 7, 9]

list1 = list(range(1,10,1))
print(list1) # [1, 2, 3, 4, 5, 6, 7, 8, 9]
list1[0] = 2
print(list1) # [2, 2, 3, 4, 5, 6, 7, 8, 9]

# 求 1～100所有的偶数和
sum = 0
for num in range(1,101,2):
    sum += num
print('1～100所有的偶数和是: %d '%sum) # 2500

# 水仙花数：三位数，每一位数字的立方和 = 三位数本身
# 123   1^3+2^3+3^3 = 123
list=[]
for num in range(100,1000):
    a = num % 10 # 个位
    b = num // 10 % 10 # 十位
    c = num // 100 # 百位

    s = str(num)
    a = int(s[2])  # 个位
    b = int(s[1]) # 十位
    c = int(s[0]) # 百位

    if a**3 + b**3 + c**3 == num:
        list.append(num)

print(list) # [153, 370, 371, 407]



print()
print('='*200)
print()










