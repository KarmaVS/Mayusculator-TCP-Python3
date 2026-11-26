import socket

cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

ip = "192.168.3.3"

cliente.connect((ip, 12000))

mensaje = input("Escribe un mensaje: ")

cliente.send(mensaje.encode("utf-8"))

respuesta = cliente.recv(1024).decode("utf-8")

print("Respuesta del servidor:", respuesta)

cliente.close()
