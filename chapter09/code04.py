'''
递归

'''

# 10阶楼梯，每次上 1 个台阶或者 2 个台阶，问一共有多少种走法

# n阶楼梯的做法，其实就是 n-1阶楼梯和n-2阶楼梯，二者走法之和

'''
1阶楼梯的走法是 1 种
2阶楼梯的走法是 2种   1+1  或者 2
3阶楼梯的走法是 3种   1+1+1 或者 1+2 或者 2+1
'''

def floor(n):
    if n == 1:
        return 1
    elif n == 2:
        return 2
    else:
        return floor(n-1) + floor(n-2)


print(floor(7))
print(floor(4))
print(floor(5))
print(floor(6))


'不用递归的方式写'

n = int(input('输入台阶数量:'))

a = [0,1,2]
result = 0

def floor2(n):
    for i in range(n+1):
        if i < 3:
            global result
            result = a[i]
        else:
            result = a[i-1] + a[i-2]
            a.append(result)

floor2(n)

print('%d 个台阶的走法数量有 %d 种'%(n,result))



