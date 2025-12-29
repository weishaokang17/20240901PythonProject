# 导入my_package这个包下面的 my_math、my_card 这两个模块
from my_package import my_math,my_card


a = my_math.total(1,2,3)
print(a) # 14

my_card.menu()

my_card.main()