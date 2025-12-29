'''
指数爆炸 的循环案例
'''


times = input('请输入折纸的次数: ')

if not times.isdigit():
    print('折纸次数必须是数字')
elif int(times) < 0:
    print('折纸次数必须是大于 0的整数')
else:
    thickness = 0.1
    for i in range(1,int(times)+1):
        thickness = thickness * 2
        print('纸对折了 %d 次后的厚度是 %f 毫米' %(i, thickness))





print('=======================================')


tableNum = input('请输入表格的数量: ')

if (not tableNum.isdigit()) or int(tableNum) <= 0:
    print('表格数量必须是大于0的整数')
else:
    tableNum = int(tableNum)
    currentValue = 1
    result = 0
    for i in range(1,tableNum+1):
        result = result + currentValue
        print('当前是第%d个表格,这个表格的麦粒数量是%d个,目前所有表格的总的麦粒数是 %d个'%(i, currentValue, result))
        currentValue = currentValue * 2




print('=======================================')




currentLevel = 1
process = 0.01
processNum = int(input('输入持续进步的天数:'))

for i in range(1,processNum+1):
    currentLevel = currentLevel + currentLevel*process
    print('第 %d天时，此时的水平是 %f'%(i, currentLevel))


currentLevel = 1
process = -0.01
processNum = int(input('请输入持续退步的天数:'))

for i in range(1,processNum+1):
    currentLevel = currentLevel + currentLevel*process
    print('第 %d天时，此时的水平是 %f'%(i, currentLevel))



