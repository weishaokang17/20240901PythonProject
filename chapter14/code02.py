from threading import main_thread

import wx
from socket import *
import threading
from concurrent.futures import ThreadPoolExecutor



class Server(wx.Frame):
    def __init__(self):
        self.is_on = False  # 服务器的启动状态
        self.server_socket = socket() #创建socket对象
        self.server_socket.bind(('0.0.0.0',9999)) #绑定ip和端口号
        self.server_socket.listen(5) #监听

        # 保存所有的客户端
        self.client_thread_dict = {}
        # 创建线程池
        self.pool = ThreadPoolExecutor(max_workers=10)


        #界面布局
        wx.Frame.__init__(self,None,title='多人聊天室',pos=(0,50),size=(450,600))
            #创建面板
        self.pl = wx.Panel(self)
            #创建按钮
                # 启动服务器
        self.start_server_btn = wx.Button(self.pl,pos=(10,10),size=(200,40),label='启动服务器')
                # 保存聊天记录
        self.save_text_btn = wx.Button(self.pl,pos=(220,10),size=(200,40),label='保存聊天记录')
            #创建聊天内容的文本框
        self.text = wx.TextCtrl(self.pl,style=wx.TE_READONLY | wx.TE_MULTILINE,size=(400,400),pos=(10,60))
        self.text.SetBackgroundColour('yellow')
        # 给按钮进行事件的绑定
        self.Bind(wx.EVT_BUTTON,self.start_server,self.start_server_btn)
        self.Bind(wx.EVT_BUTTON,self.save_text,self.save_text_btn)


    #启动服务器
    def start_server(self,event):
        if not self.is_on:
            self.is_on = True
            # 创建现场
            main_thread = threading.Thread(target=self.main_thread_fun)
            # 设置为守护线程
            main_thread.daemon =True
            # 启动线程
            main_thread.start()

    #保存聊天内容
    def save_text(self,event):
        print('保存')
        record = self.text.GetValue()
        with open('record.log','a+',encoding='utf-8') as f:
            f.write(record)

    def main_thread_fun(self):
        while self.is_on:
            client_socket, client_address = self.server_socket.accept()
            print(client_socket,client_address)
            client_name = client_socket.recv(1024).decode('utf-8')
            print(client_name)

            client_thread = ClientThread(client_socket,client_name,self)
            # 保存客户端线程
            self.client_thread_dict[client_name] = client_thread
            self.pool.submit(client_thread.run)
            self.send(f'【服务器通知】欢迎{client_name}进入聊天室')

    def send(self,text):
        self.text.AppendText(text)
        for client in self.client_thread_dict.values():
            if client.isConnected:
                client.client_socket.send(text.encode('utf-8'))


class ClientThread(threading.Thread):
    def __init__(self,socket,name,server):
        threading.Thread.__init__(self)
        self.client_socket = socket
        self.client_name = name
        self.server = server

    def run(self):
        while self.is_on:
            text = self.client_socket.recv(1024).decode('utf-8')
            if text == '断开连接':
                self.is_on = False
                self.server.send('【服务器消息】%s离开了聊天室'%self.name)
            else:
                self.server.send('【%s】%s'%(self.client_name,text))
        self.client_socket.close()




#程序入口
if __name__ == '__main__':
    # 创建应用程序对象
    app = wx.App()

    #创建服务器窗口
    server = Server()
    #显示服务器窗口
    server.Show()

    #一直显示
    app.MainLoop()