"""
定义整数变量 student_no ，输出 我的学号是 0000001
student_no = 1

"""

student_no = 1
print("我的学号是%07d" %student_no)


'''
定义⼩数 price 、 weight 、 money ，输出 ⼿机单价 8999 元，购买 5 台，需要⽀付 44995 元
'''

price = 8999
num = 5
totalPrice = price * num

print("手机单价 %d 元，购买 %d 台，需要支付 %d 元" %(price,num,totalPrice),end="\n\n")


'''
定义⼀个⼩数 scale ，输出 数据⽐例是 10.00%
'''

scale = 10

print("数据比例是 %.2f"%scale,end='\n\n')



'''
输⼊名字，保存到字符串变量 name ，输出 我的名字叫 XX，请多多关照！
'''
name = input("请输入你的名字: ")

print("我的名字叫 %s ，请多多关照" %name)


'''
输⼊学号，保存到变量 student_no ，输出 我的学号是 XX
'''
student_no = input("请输入你的学号: ")

print("我的学号是 %08d" % int(student_no))



'''
输⼊⼩数 price 、 weight 、 money ，输出 ⼿机单价 XX 元，购买了 XX 台，需要⽀付XX 元
'''

price = 1999.5
weight = 4
totalPrice = price * weight

print("手机单价 %.02f 元，购买了 %d 台，需要支付 %.2f 元" %(price,weight,totalPrice))




"""
输⼊⼀个⼩数 scale ，输出 数据⽐例是 XX.00%
"""

scale = 10.974

print("数据比例是 %.02f %%" %scale)

