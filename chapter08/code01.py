'''
常见错误与异常

'''
# prlnt('hello world') # NameError: name 'prlnt' is not defined. Did you mean: 'print'?
print('hello world')

a = '美国加油，干死中国'
print(a)

# print(aa) # NameError: name 'aa' is not defined. Did you mean: 'a'?
# print(b) # NameError: name 'b' is not defined


if 'he' == 'hi':   #   indentation    凹进,缩格,缩进的意思
# print('hello') # IndentationError: expected an indented block after 'if' statement on line 15
    print("hello")

# 上面这行报错，是因为 if里面的 print 语句，该缩进时没有缩进

# print(3+'2') # TypeError: unsupported operand type(s) for +: 'int' and 'str'


t = (1,3,7)
# t[2]=5  # TypeError: 'tuple' object does not support item assignment         因为元组内的元素不可更改

# t.append(2) # AttributeError: 'tuple' object has no attribute 'append'     元组没有 append 这个方法
#print(t[3]) # IndexError: tuple index out of range   上面的 t这个元组，只有 3 个元素，最大索引是 2

d = {'name':'美国','job':'干死中国'}
# print(d['age'])  # KeyError: 'age'   因为 d 这个字典里面，没有 age这个 key



