'''
日记本

'''


def write_txt():
    date = input('请输入日期 %Y-%m-%d的格式 : ')
    file = open('dir/notebook.txt',mode='a',encoding='utf-8')
    content = input('请输入日记内容: ')
    file.write('pythonNotes\n')
    file.write(date+'\n')
    file.write(content+'\n')
    file.close()
    return True


def read_txt(day=False):
    file = open('dir/notebook.txt', mode='r', encoding='utf-8')
    content = file.read()
    if day == '-1':
        content.replace('pythonNotes\n','')
        print(content)
        return True
    else:
        content = content.split('pythonNotes\n')
        for i in content:
            if i[0:10:1] == day:
                print(i)
                return True
        return False




def quit():
    print('感谢使用该笔记本，欢迎下次再来')



def menu():
    print('*'*40)
    print('''欢迎使用 Python 日记本系统
            1. 记录日记
            2. 查询日记
            3. 退出系统''')
    print('*'*40)



def main():
    menu()

    while True:
        op = input('请输入操作序号：')
        if op == '1':
            result = write_txt()
            if result:
                print('日记保存成功')
        elif op == '2':
            day = input('请输入要查询的日期 %Y-%m-%d的格式 查询全部请输入-1：')
            result = read_txt(day)
            if result:
                print('日记已加载完毕')
            else:
                print('未找到该日期下的日记信息')
        elif op == '3':
            quit()
            break
        else:
            print('操作有误，请重新输入')





