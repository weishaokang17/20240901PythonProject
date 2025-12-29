# socket 的服务端



import socket

# 创建 socket 对象
sk = socket.socket()
# 绑定 ip和端口号
sk.bind(('0.0.0.0', 8090))
# 设备监听
sk.listen(5)
# 等待客户端连接
conn, addr = sk.accept()

print(conn)
print(addr)


while True:
    #接收客户端的请求数据，最多接收 1024字节
    accept_data = conn.recv(1024)
    print('接收到客户端发送的信息:',accept_data.decode('utf-8'))
    send_data = '服务器端收到🫡数据'
    conn.send(send_data.encode('utf-8'))