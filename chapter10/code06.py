import time

t = time.time() # 返回系统当前时间，距离 1970年的 秒数，小数点后面是微秒数

print(t) # 1759901635.331588



t=time.localtime() # 获取结构化的时间
print(t)

print(type(t)) # <class 'time.struct_time'>

print(t.tm_year, type(t.tm_year))  # 2025 <class 'int'>


s = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime()) # 2025-10-08 13:37:49
print(s)




print()
print('+'*300)
print()






