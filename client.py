import socket  # Імпортуємо бібліотеку для роботи з мережею

# Створюємо клієнтський сокет
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Підключаємося до сервера (на цьому ж комп’ютері)
client_socket.connect(('localhost', 12345))

# Вводимо ім’я користувача
name = input("Введіть своє ім’я: ")
client_socket.send(name.encode())  # Надсилаємо ім’я на сервер

# Отримуємо перше повідомлення від сервера — привітання
message1 = client_socket.recv(1024).decode()
print("Сервер:", message1)

# Отримуємо друге повідомлення — запит про напій
message2 = client_socket.recv(1024).decode()
print("Сервер:", message2)

# Вибираємо напій і надсилаємо його серверу
choice = input("Ваша відповідь (чай/кава): ")
client_socket.send(choice.encode())

# Отримуємо фінальне повідомлення від сервера
final_message = client_socket.recv(1024).decode()
print("Сервер:", final_message)

# Закриваємо з’єднання
client_socket.close()
