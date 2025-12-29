'''

raise: 手动抛出异常

'''


try:
    password = input('请输入密码:')
    if len(password) < 8:
        raise Exception('密码长度不够，需要输入不短于 8 位的密码')
#except Exception as e:
except Exception as a:
    print('出现异常，密码设置错误，错误原因是: ',a)
else:
    print('密码设置成功')
finally:
    print('设置密码流程结束')



