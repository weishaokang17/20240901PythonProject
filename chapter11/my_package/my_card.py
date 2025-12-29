# 练习，做一个名片管理系统
from cmath import phase

keys = ['name','phone','qq','email']
cards = [
    {
      'name':'美国加油，干死中国',
      'phone':4792,
      'qq':123,
      'email':'mt5t4@163.com'
    },{
      'name':'绿巨人',
      'phone': 98345,
      'qq':891,
      'email':'1234t4@163.com'
    },{
      'name':'美国队长',
      'phone' :  1234567,
      'qq':181,
      'email':'1234@163.com'
    }
]

# menu()

def menu():
    print('*'*40)
    print('''
    欢迎使用【名片管理系统】
    1. 新建名片
    2. 显示全部
    3. 查询名片
    0. 退出系统
    ''')
    print('*' * 40)




def add(name,phone,qq,email):
    dict = {
        'name':name,
        'phone':phone,
        'qq':qq,
        'email':email
    }
    cards.append(dict)
    return True

def show_all():
    for card in cards:
        for k,v in card.items():
            print(k,v,end='  ',sep=':')
        print()

def query(key,value):
    for card in cards:
        if str(card[key]) == str(value):
            return card
    return False

def modify(key,oldValue,name,phone,qq,email):
    for card in cards:
        if str(card[key]) == str(oldValue):
            card['name'] = name
            card['phone'] = phone
            card['qq'] = qq
            card['email'] = email

def delete(key,value):
    for card in cards:
        if str(card.get(key)) == str(value):
            # cards.pop(cards.index(card))
            cards.remove(card)



def quit():
    print('感谢你使用名片管理系统，下次再见')


def main():
    menu()

    while True:
        operation = input('请输入你要操作的序号:')

        if operation == '1':
            name = input('请输入你的姓名:')
            phone = input('请输入你的联系方式:')
            qq = input('请输入你的qq:')
            email = input('请输入你的电子邮箱:')
            if add(phone=phone,qq=qq,email=email,name=name):
                print('名片添加成功')
            else:
                print('名片添加失败')
        elif operation == '2':
            show_all()
        elif operation == '3':

            key = input('请输入要查询的项:')
            while True:
                if key not in keys:
                    key = input('输入有误，请重新输入要查询的项: ')
                else:
                    break

            value = input('请输入要查询的值:')

            card = query(key,value)
            if card:
                operation2 = input('输入 4 修改名片，输入 5 删除名片')
                if operation2 == '4':
                    name = input('请输入你的姓名:')
                    phone = input('请输入你的联系方式:')
                    qq = input('请输入你的qq:')
                    email = input('请输入你的电子邮箱:')
                    modify(key,value,name,phone,qq,email)
                elif operation2 == '5':
                    delete(key,value)
                else:
                    print('输入有误')
            else:
                print('没有查询到该名片信息')


        elif operation == '0':
            quit()
            break
        else:
            print('输入有误，请重试')




