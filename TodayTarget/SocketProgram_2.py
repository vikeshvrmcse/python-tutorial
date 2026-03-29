from socket import*
socket=socket()
print(f"before connection establishment...")
conn=socket.connect(('localhost',3033))
print(f'connection has created')
socket.send("Hi I'm sending images, Are you prepared... :\n".encode('utf-8'))
# print(conn.__name__)
socket.close()