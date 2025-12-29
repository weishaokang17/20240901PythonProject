

year = 2024
month = 9
day = 12

# 格式如下
print('今天是%d年%d月%d日' %(year,month,day))

print('明天是%d年%d月%d日' %(year,month,13))

print('今天是%d年' %year) #  %后面如果只有1个变量，就可以不用括号把%后面的变量扩起来了

# 加一行空行
print()

'''
    %s	字符串
    %d	有符号十进制整数
        %6d 表示输出的整数显示6位数， 
        %06d  表示输出的整数显示6位数，如果长度不足6位，使用0补全，不指定用什么补全时，默认是会用空格补全的
            
    %f	浮点数，
        如果是写成%f，默认小数点右面显示6位，不足6位就补0
        %.2f 表示小数点后只显示两位，不足两位就补0，超过两位就四舍五入
    %%	输出 %
'''

print('今天是%5d年%d月%d日' %(year,month,day),end='\n\n')

print('今天是%05d年%d月%d日' %(year,month,day),end='\n\n')

print('今天是%3d年%d月%d日'%(year,month,12),end='\n\n') #可以看到，year是四位长度，当写保留3位时，仍然是输出了4位

print("-----------------------------------------",end='\n\n')

print('今天是%d年%02d月%d日' %(year,month,day),end='\n\n') #9月，输出09月，因为02d，不足2位，用0补齐了
print('今天是%d年%2d月%d日' %(year,month,day),end='\n\n') #9月，输出 9月，因为2d，不足2位，默认用空格补齐了

print('今天温度是%f度'%(31.577)) # 今天温度是31.577000度
print('今天温度是%.2f度'%(32.567)) # 今天温度是32.57度
print('今天温度是%.2f度'%(32.5),end='\n\n') # 今天温度是32.50度


week = '四'
city = '上海'
weather = '晴'
temp = 32.4

print('今天是%d年%02d月%02d日，星期%s，地址%s，天气%s，温度%.2f度。'%(year,month,day,week,city,weather,temp))

print('今天是%d年%02d月%02d日'%(year,month,day),'星期%s'%(week),'地址%s'%(city),'天气%s'%(weather),'温度%.2f度'%(temp),sep='，',
      end='。\n\n')

print('今天是%d年%02d月%02d日'%(year,month,day),'星期%s'%(week),'地址%s'%(city),'天气%s'%('多云转晴'),
      '温度%.2f度'%(33.47),sep=',',
      end='。\n\n')