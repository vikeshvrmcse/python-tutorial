from socket import*

socket=socket()
socket.bind(('localhost',3033))
print(f'Server is ready for connections...')

socket.listen(4)
client_obj, client_ip_addr=socket.accept()
print(f"Connection successful\nclient ip address: ",client_ip_addr)
print(f"Client message: {client_obj.recv(1024).decode('utf-8')}")
socket.close()

print('==============')