'''
输入年月日，输出这是这一年的第几天
'''

arg = input('输入 yyyy-MM-dd格式的年月日: ')
datetime = arg.split('-')

print(type(datetime))

year = int(datetime[0])
month = int(datetime[1])
day = int(datetime[2])

monthDays = [0,31,28,31,30,31,30,31,31,30,31,30,31]

# 判断这一年是否是闰年   0是 False,1是 True
if (not year % 400) or (year % 100 and not year % 4):
    monthDays[2] = 29

resultDays = 0
for i in range(len(monthDays)):
    if month == i:
        resultDays += day
        break
    else:
        resultDays += monthDays[i]
#else:
print('%s 这一日期是%d 年的第 %d 天' % (arg, year, resultDays))


