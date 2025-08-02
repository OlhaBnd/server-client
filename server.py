import socket  # Імпортуємо бібліотеку для роботи з мережею

# Створюємо серверний сокет (наш "телефон")
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Прив’язуємо його до адреси (localhost = поточний комп’ютер) і порту
server_socket.bind(('localhost', 12345))

# Чекаємо підключення одного клієнта
server_socket.listen(1)
print("Сервер працює. Очікування клієнта...")

# Приймаємо підключення
connection, address = server_socket.accept()
print(f"Підключено клієнта з IP: {address[0]}")  # Виводимо IP-адресу клієнта

# Отримуємо ім’я клієнта
client_name = connection.recv(1024).decode()
print(f"Клієнт надіслав ім’я: {client_name}")

# Надсилаємо привітання
greeting = f"Вітаю {client_name} на сервері!"
connection.send(greeting.encode())

# Додаємо запит: хочеш чай чи каву?
connection.send("Що бажаєш: чай чи каву?".encode())

# Отримуємо відповідь клієнта
drink_choice = connection.recv(1024).decode()
print(f"{client_name} вибрав: {drink_choice}")

# Відправляємо фінальне повідомлення
connection.send(f"Добре, {client_name}, пригощайся {drink_choice}!".encode())

# Закриваємо з’єднання
connection.close()
server_socket.close()
