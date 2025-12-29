
import wx



class MyFrame(wx.Frame):
    # 构造方法
    def __init__(self):
        wx.Frame.__init__(self,None,title='USA kill China',size=(900,700))
        # 创建面板
        pl = wx.Panel(self)
        # 创建静态文本
        static_text = wx.StaticText(pl,label='欢迎学习 wxPython',pos=(70,60))
        #  创建按钮
        btn = wx.Button(pl,label='start',pos=(100,100))

# 创建应用程序对象
app = wx.App()
# 创建窗口
frame = MyFrame()
# 显示窗口
frame.Show()

# 进入主循环，让窗口一直显示
app.MainLoop()