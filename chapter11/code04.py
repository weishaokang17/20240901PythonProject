'''
with语句
'''
try :
    f = open('dir/text01.text',mode='r',encoding='utf-8')
    print(f.read())
finally:
    f.close()

print('+'*200)

with open('dir/text01.text',mode='r',encoding='utf-8') as f:
    print(f.read())


'''上面两种写法，效果一模一样'''

