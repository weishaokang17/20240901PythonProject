
'''
while循环

'''
i = 1
while i <= 100:
    print('这是第 %d遍 Hello Python'%i)
    i += 1

print('循环结束')



'''
高斯求和

求 1 到 10000 所有整数的和
'''

i = 1
sum = 0
while i <= 10000:
    # sum = sum + i
    sum += i
    i += 1

print('%d到%d的所有整数的和是%d'%(1,10000,sum))
