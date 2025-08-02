import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server_socket.bind(('localhost', 12345))
server_socket.listen(1)

connection, address = server_socket.accept()
client_name = connection.recv(1024).decode()
connection.send(f"Вітаю {client_name} на сервері".encode())

connection.close()
server_socket.close()
