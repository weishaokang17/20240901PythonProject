# socket的客户端



import socket

# 创建 socket 对象
sk = socket.socket()
# 连接服务器
sk.connect(('127.0.0.1', 8090))



# while 1: # 其实就是 while True
while 2: # 其实就是 while True
    send_data = input('请输入你要发送的内容:')
    # 发送数据到服务器
    sk.send(send_data.encode('utf-8'))
    # 等待服务器响应  一次最多接收 1024字节的数据
    answer = sk.recv(1024)
    # 打印服务器的响应
    print('接收到服务器的响应: ',answer.decode('utf-8'))
