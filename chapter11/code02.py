'''
关闭文件

'''



# 打开文件
f = open('dir/text01.text',mode='a',encoding='utf-8')

# 写入文件内容
f.write('美国导弹，轰塌北京天安门\n')
f.write('电气工程及其自动化')

f.writelines(['hello, Python\n','python吊打 Java'])
# 关闭文件
f.close()
