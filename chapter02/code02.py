
year = 2024
print(year)

year = 2025
print(year)


money = '十元'
money = 10
# 可以看到，money这个变量，重新赋值后，money从字符串类型变成了数字类型

print(money)


height = '1米75'
print(height)
print(type(height))

height = 175
print(type(height))
print("身高是 %d 里面" %height)

height = 1.75
print(type(height))
print("身高是 %.2f 米" %height)



'''
苹果5.5元一斤，共买7斤
今天超市搞活动，只要消费就减 5 块钱
请计算购买金额

'''

price = 5.5
weight = 7
ecouple = 5

totalPrice = price * weight - ecouple

print("总共消费是: %.2f 元" %totalPrice)