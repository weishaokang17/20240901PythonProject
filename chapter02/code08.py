'''
练习：
这里有 10 个苹果，
小A 拿走了 2 个，
小B 拿走了 4 个，
小C 拿走剩下的所有的苹果。

我们想知道：
小A 和 小B 两个人一共拿走多少苹果？
小C 能拿走多少苹果？


'''
apple_total = 10
a = 2
b = 4
c = apple_total - a - b

print("小A 和 小B 两个人一共拿走了 %d 个苹果" %(a+b))
print("小C拿走了 %d 个苹果" %(c))



'''
mia 支付宝账户里面有100元。经过了下面的操作： 
往里面存了 10 元； 
购物花掉了 20 元；
把里面的钱全部取出。


 请在每次操作后输出账户余额

'''

total_money = 100


current_money = total_money + 10
print("mia 支付宝账户里面存了10元，还剩 %d元" %current_money)
current_money = current_money - 20
print("mia 支付宝账户里面取了20元，还剩 %d元" %current_money)
print("mia 支付宝账户里面取了20元，还剩 %d元" %(current_money - current_money))
