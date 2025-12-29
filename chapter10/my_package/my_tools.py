import random
import time

'''
生成一个六位的随机数字组合
'''
def get_smscode():
    result = ''
    for i in range(6):
        s = random.randint(0,9)
        result += str(s)
    return result



'''
生成一个四位的随机英文小写字母组合
'''

def random_char(upper=True):
    result = ''
    for i in range(4):
        if upper:
            t = random.randint(97,122)
        else:
            t = random.randint(ord('A'),ord('Z'))
        result += chr(t)
    return result

def get_time():
    return time.strftime('%Y-%m-%d %H:%M:%S', time.localtime())
# print(random_char(False))
