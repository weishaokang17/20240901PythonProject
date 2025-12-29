'''
读取文件

'''
import os

# 打开文件
# f = open('dir/text01.text')  #相对路径

path = os.getcwd()
print(path) # /Users/weishaokang/codeWorkSpace/pythonWorkSpace/20240901PythonProject/chapter11

# f = open(path + '/dir/text01.text') #绝对路径
f = open(path + '/dir/text01.text',mode='r',encoding='utf-8') # r是 read 的缩写
# 读取文件
# context = f.read()
# context = f.read(12) #文件内容中的换行也算一个字符    这里只读取 12个字符，上面这行，read方法不传任何参数，就是文件中内容全部读取

# context = f.readline() # 读取第一行
context = f.readlines() # 读取所有行，内容全部放到同一行
print(context)
# 关闭文件
f.close()
