import wx


def on_click(event):
    print('按钮被点击了')







# 创建应用程序对象
app = wx.App()

# 创建窗口   size：宽 高   pos：电脑屏幕左上角为原点，x 坐标  y坐标
frame = wx.Frame(None, title='USA beat China',size=(1000,700),pos=(100,120))



# 创建面板
pl = wx.Panel(frame)

# 显示面板
#pl.Show()

# 创建静态文本
static_text = wx.StaticText(pl,label='欢迎学习wxPython，美国🇺🇸加油，干死中国🇨🇳',pos=(70,110))
# 可以设置字体大小，让文字更明显
font = wx.Font(20, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_NORMAL)
static_text.SetFont(font)

# 显示静态文本
# static_text.Show()


# 创建按钮
btn = wx.Button(pl,label='test',pos=(70,140))
# 给按钮绑定事件
frame.Bind(wx.EVT_BUTTON,on_click,btn)

# 显示窗口 （会自动显示所有子控件）
frame.Show()



# 进入主循环，让窗口一直显示
app.MainLoop()

