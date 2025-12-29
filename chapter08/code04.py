'''
设计出一个计算器
'''

while True:
    result = None
    try :
        firstNum = input('请输入一个运算式中第一个数字，例如，2，5.5，-8.4  \n')
        formula= input('请输入运算式，例如 +，-，x，➗，² \n')
        secondNum = input('请输入一个运算式中第二个数字，例如，4，5.7，-0.7  \n')
        if formula == '+':
            result = float(firstNum) + float(secondNum)
        elif formula == '-':
            result = float(firstNum) - float(secondNum)
        elif formula == 'x':
            result = float(firstNum) * float(secondNum)
        elif formula == '➗':
            result = float(firstNum) / float(secondNum)
        elif formula == '²':
            result = float(firstNum) ** float(secondNum)
        elif formula == 'exit':
            break
        else:
            raise Exception('输入格式不正确')
    except ZeroDivisionError:
        print('被除数不能为 0')
    except Exception as error:
        print(error)
    finally:
        if result is not None:
            print('运算结果是:',result)


print('感谢您使用本计算器！')



'''
上面的代码，当遇到 break 时，会先跳到 finally 里面，执行完 finally 的代码，然后，才跳出 while 循环。 
'''

