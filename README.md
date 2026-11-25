
# Mayusculator TCP - Python 3

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)
![TCP](https://img.shields.io/badge/Protocolo-TCP-green)
![Debian](https://img.shields.io/badge/Servidor-Debian-red?logo=debian)
![Ubuntu](https://img.shields.io/badge/Cliente-Ubuntu-orange?logo=ubuntu)
![SRI](https://img.shields.io/badge/Asignatura-SRI-lightgrey)

## Descripción

Mayusculator es una aplicación cliente-servidor desarrollada
en Python 3 que utiliza sockets TCP para establecer una
comunicación entre dos equipos.

El cliente envía un mensaje en minúsculas al servidor.
El servidor recibe el mensaje, lo convierte a mayúsculas
y devuelve el resultado al cliente.

Esta práctica pertenece a la asignatura de Sistemas de
Redes e Internet (SRI).

## Objetivos

- Comprender el funcionamiento del protocolo TCP.
- Trabajar con sockets en Python 3.
- Adaptar el código a Python 3.
- Configurar una dirección IP estática.
- Establecer una comunicación entre Debian y Ubuntu.

## Entorno de trabajo

| Característica | Configuración |
|---|---|
| Servidor | Debian |
| Cliente | Ubuntu |
| Lenguaje | Python 3 |
| Versión Python del servidor | 3.13.5 |
| Protocolo | TCP |
| IP del servidor | 192.168.3.3 |
| Máscara de red | 255.255.255.0 |
| Puerto | 12000 |
| Interfaz de red del servidor | enp0s3 |

## Funcionamiento

El funcionamiento de la aplicación se divide en los
siguientes pasos:

1. El servidor inicia un socket TCP.
2. El servidor espera conexiones en el puerto 12000.
3. El cliente se conecta al servidor.
4. El usuario introduce un mensaje.
5. El servidor recibe el mensaje y lo convierte a mayúsculas.
6. El cliente recibe y muestra la respuesta.

## Estructura del repositorio

    Mayusculator-TCP-Python3/
    ├── README.md
    ├── cliente/
    │   └── TCPcliente_mayu.py
    ├── servidor/
    │   └── TCPservidor_mayu.py
    └── capturas/
        ├── ip_debian.png
        ├── puerto_tcp.png
        ├── servidor_tcp.png
        └── cliente_ubuntu.png

## Instalación y ejecución

No es necesario instalar librerías adicionales, ya que
socket forma parte de la biblioteca estándar de Python.

### Servidor - Debian

Accedemos al directorio del servidor y ejecutamos:

    python3 TCPservidor_mayu.py

El servidor queda esperando conexiones.

### Cliente - Ubuntu

Configuramos la dirección IP y el puerto del servidor:

    serviNombre = '192.168.3.3'
    serviPuerto = 12000

Ejecutamos el cliente:

    python3 TCPcliente_mayu.py

Introducimos un mensaje y comprobamos la respuesta.

## Adaptación a Python 3

En Python 3, los sockets trabajan con bytes. Para enviar
y recibir cadenas de texto se utilizan los siguientes métodos:

- `encode("utf-8")`: convierte el texto en bytes.
- `decode("utf-8")`: convierte los bytes en texto.
- `input()`: permite introducir mensajes por teclado.
- `upper()`: convierte el mensaje a mayúsculas.

## Capturas de la práctica

### 1. Configuración de la dirección IP

Se configura una dirección IP estática en Debian para
que el servidor mantenga siempre la misma dirección.

![Configuración IP](capturas/ip_debian.png)

### 2. Comprobación del puerto TCP

Se comprueba que el servidor está escuchando en el
puerto TCP 12000 mediante el comando:

    sudo ss -tlnp | grep 12000

![Puerto TCP](capturas/puerto_tcp.png)

### 3. Ejecución del servidor

El servidor Debian recibe el mensaje enviado desde
el cliente Ubuntu.

![Servidor Debian](capturas/servidor_tcp.png)

### 4. Ejecución del cliente

Desde Ubuntu se envía un mensaje al servidor y se
comprueba la respuesta en mayúsculas.

![Cliente Ubuntu](capturas/cliente_ubuntu.png)

## Conclusión

Esta práctica permite comprender el funcionamiento de
las comunicaciones TCP mediante una aplicación sencilla
de arquitectura cliente-servidor.

También permite trabajar con la configuración de red,
los puertos y el tratamiento de cadenas en Python 3.

## Referencias

- [Documentación oficial de Python](https://docs.python.org/es/3/)
- [Documentación de sockets](https://docs.python.org/es/3/library/socket.html)
- [Guía de programación con sockets](https://docs.python.org/3/howto/sockets.html)

## Autores

- Nombre y apellidos del alumno 1
- Nombre y apellidos del alumno 2

---

Proyecto académico - Sistemas de Redes e Internet (SRI)

