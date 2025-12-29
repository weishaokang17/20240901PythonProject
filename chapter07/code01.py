# 用户名   密码   黑名单

users = {
    'xiaoming':{'name':'xiaoming','password':'1234','status':True},
    'xiaogang':{'name':'xiaogang','password':'12345$','status':True},
    'xiaowang':{'name':'xiaowang','password':'#1345$','status':False},
    'xiaoli':{'name':'xiaoli','password':'1345','status':True}
}

print(users)


for i in range(3):
    username = input("请输入账号：")
    password = input("请输入密码：")
    if username not in users:
        print('账号不存在')
    else:
        if not users[username]['status']:
            print('账号失效')
        elif password != users[username]['password']:
            print('密码错误')
        else:
            print('登录成功')
            break
else:
    print('错误次数已达 3 次')









