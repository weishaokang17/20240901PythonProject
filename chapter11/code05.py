'''
处理 csv 文件
'''





with open('dir/data.csv',mode='r',encoding='utf-8') as file:
    contents = file.read()
    print(contents)






import csv


with open('dir/data.csv',mode='r',encoding='utf-8') as f:
    cf = csv.reader(f)
    print(cf)
    for item in cf:
        print(item)


print()

with open('dir/data.csv',mode='r',encoding='utf-8') as f:
    cf = csv.reader(f)
    head = next(cf) #获取第一行信息，即表头信息
    print(head,end='\n\n')
    for item in cf:
        print(item)


print()

with open('dir/data.csv',mode='r',encoding='utf-8') as f:
    cf = csv.reader(f)
    head = next(cf) #获取第一行信息，即表头信息
    scores=[]
    for item in cf:
        scores.append(int(item[2]))
    print(f'平均成绩是:{sum(scores)/len(scores)}')


print(end='\n\n\n')


'''
with open('dir/data.csv',mode='a',encoding='utf-8') as f:
    cf = csv.writer(f)
    cf.writerow(['Bob','golang','75'])

    list = [['lily','c++','87'],['lily','python','95'],['lily','c#','84']]
    cf.writerows(list)
'''






from my_package import my_tools
import random


s = set()
while True:
 s.add(my_tools.random_char())
 if len(s) >= 25:
     break

l = ['电子信息科学与技术','自动化','机械工程','电气工程','微电子科学与工程']

with open('dir/data.csv',mode='a',encoding='utf-8') as f:
    cf = csv.writer(f)
    for item in s:
        for i in l:
            cf.writerow([item,i,random.randint(60,100)])












