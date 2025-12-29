'''
正则表达式

'''

def id_no_match():
    id_no = input('请输入一个身份证号: ')

    if len(id_no) != 18:
        print('身份证号长度输入有误')
    elif not id_no[0:17].isdigit():
        print('身份证号输入有误')
    elif not (id_no[-1].isdigit() or id_no[-1] == 'X'):
        print('身份证号输入有误')
    else:
        print('身份证号输入正确')


import re

result = re.match('hello','hello python')
print(result)

result = re.match('hello','美国加油，干死中国')
print(result)

print('+'*200)

# 检测字符串的第一个字符，是否是数字
result = re.match(r'\d','12345678')
print(result)

result = re.match(r'\d','uw73t45678')
print(result)

# 检测整个字符串，是否是纯数字
result = re.match(r'\d+','12345678')
print(result)

result = re.match(r'\d+','uw73t45678')
print(result)


result = re.match(r'\d+','94uw73t45678')
print(result)

print('-'*200)



# 检测 字符串里面，第一个字符是否是数字、字母、下划线
result = re.match(r'\w','uw73t45678')
print(result)

result = re.match(r'\w','73t45678')
print(result)

# 检测 字符串里面，整个字符串是否是数字、字母、下划线
result = re.match(r'\w+','uw73t45678')
print(result)


result = re.match(r'\w+','94uw73t45678')
print(result)

result = re.match(r'\w+','94u&&&*3t45678')
print(result)


'''
正则表达式的详细学习，这里就不展开了
'''







