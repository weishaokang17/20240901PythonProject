
import wx
import random



class MyFrame(wx.Frame):
    # 抽奖列表
    name_list = [' Bob',"Tom",'Marry','Tina','Peter']

    # 构造方法
    def __init__(self):
        wx.Frame.__init__(self,None,title='抽奖器',size=(900,700),pos=(150,150))
        # 创建面板
        self.pl = wx.Panel(self)
        # 设置背景颜色
        self.SetBackgroundColour(wx.GREEN)

        # 创建静态文本
        self.static_text = wx.StaticText(self.pl,label='欢迎使用抽奖器',pos=(70,60))
        # 创建字体
        font = wx.Font(14,wx.FONTFAMILY_SWISS,wx.FONTSTYLE_NORMAL,wx.FONTWEIGHT_BOLD)
        # 静态字体设置成自己创建的字体
        self.static_text.SetFont(font)

        #  创建开始按钮
        self.btn_start = wx.Button(self.pl,label='开始抽奖',pos=(100,100))
        #  创建结束按钮
        self.btn_stop = wx.Button(self.pl, label='结束抽奖', pos=(300, 100))
        # 绑定开始抽奖的事件
        self.Bind(wx.EVT_BUTTON,self.on_click,self.btn_start)
        # 绑定结束抽奖的事件
        self.Bind(wx.EVT_BUTTON,self.stop,self.btn_stop)

    def on_click(self,event):
        # print('click')
        # self.static_text.SetLabelText(random.choice(MyFrame.name_list))
        self.timer = wx.Timer(self) # 创建了一个定时器
        self.Bind(wx.EVT_TIMER,self.update_name,self.timer)
        self.timer.Start(200) # 每隔 200毫秒，定时器就会执行一次

    def update_name(self,event):
        self.static_text.SetLabelText(random.choice(MyFrame.name_list))

    def stop(self,event):
        self.timer.Stop() # 停止计时


if __name__ == '__main__': # python程序的主入口

    # 创建应用程序对象
    app = wx.App()
    # 创建窗口
    frame = MyFrame()
    # 显示窗口
    frame.Show()

    # 进入主循环，让窗口一直显示
    app.MainLoop()