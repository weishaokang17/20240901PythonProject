import random
import time
import turtle
from my_package import my_tools

pen = turtle.Turtle()

pen.forward(150)
pen.left(45) # 向左转 45度
pen.forward(200)


pen.color('red')
pen.left(45)
pen.forward(200)
pen.left(45)
pen.color('green')
pen.left(45)
pen.forward(200)
pen.left(45)
pen.color('blue')
pen.forward(200)

# turtle.done() # 这一行的作用，让窗口停下来，不然等程序执行完，绘画的窗口会马上关闭  看不出效果

time.sleep(4) #暂停 4 秒

pen.clear() # 清空之前画的


pen.write('hello',font=('Arial',30,'bold'),align='center')
pen.forward(200)

pen.color('blue')
pen.write('美国加油，干死中国',font=('Arial',40,'bold'),align='center')

time.sleep(3) #暂停 3 秒

pen.clear()


pen.speed(0) # 这个方法，加快了绘画的速度
for i in range(182):
    pen.color('green')
    pen.forward(200)
    pen.left(85)


time.sleep(3)
pen.clear()


pen.backward(70) # 往左平移 70个单位

color_list = ['red', 'green', 'blue','yellow','black']

while True:
    time.sleep(0.97)
    pen.clear()
    pen.color(random.choice(color_list))
    pen.write(my_tools.get_time(),font=('Arial',30,'bold'),align='center')






