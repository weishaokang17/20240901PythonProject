import my_module01

# 如果上面第一行  import my_module01 注释掉，那么下面这行，只导入了 add方法和 author 这个变量，那么下面调用my_module01这个模块的 total方法时，会报错，现实没有该方法
# from my_module01 import add,author

# from my_module01 import *   这一行，和上面的import my_module01效果一样，都是导入my_module01这个模块的全部

# 用 from my_module01 import ... 这种方式导入， 在调用时，前面可以不加my_module01这个模块名  例如导入了 total 这个方法，调用这个方法时，前面不用加my_module01这个模块名

# from my_module01 import total as t   这种写法，就是说，下面要使用my_module01模块下的 total()这个方法，名字应该用 t

result = my_module01.total(1,2,7,4,2,3)
print(result) # 83

result02 = my_module01.total(1,2,4,2)
print(result02) # 25


print(my_module01.author)



