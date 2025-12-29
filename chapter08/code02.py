'''
try
'''


try:
    print('有可能出现异常的代码 开始')
    3 + '2'
    print('有可能出现异常的代码 结束')
except:
    print('出现了异常')


print()
print('+' * 200,end='\n\n')


try:
    n = int(input('请输入一个数字:'))
    n = 5/n
    print(n)
except:
    print('出现异常，输入的数字有问题')


'''
n = int(input('请输入一个数字:'))
n = 5/n
print(n)
'''


# ValueError: invalid literal for int() with base 10: '要'
# ZeroDivisionError: division by zero

# 如果不使用异常，那就需要用 if elif else这样来处理可能出现的异常
n = input('请输入一个数字:')
if n.isdigit():
    n = int(n)
#    if n == 0:
    if not n:
      print('输入的数字不能为 0')
    else:
        n = 5 / n
        print(n)
else:
    print('输入的不是数字')






try:
    n = int(input('请输入一个数字:'))
    n = 5/n
#except ValueError:
except ValueError as e:
    print('您的输入有误，输入的不是数字')
    print('原始报错信息',e)
except ZeroDivisionError as e:
    print('您的输入有误，不能输入 0 ')
    print('原始报错信息',e)
else:
    print('5/n的结果是:',n)
finally:
    print('流程结束')
