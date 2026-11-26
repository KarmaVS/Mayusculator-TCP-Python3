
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

1. El servidor inicia un socket TCP.
2. El servidor espera conexiones en el puerto 12000.
3. El cliente se conecta al servidor.
4. El usuario introduce un mensaje.
5. El servidor recibe el mensaje y lo convierte a mayúsculas.
6. El cliente recibe y muestra la respuesta.

## Estructura del repositorio

    Mayusculator-TCP-Python3/
    ├── .gitignore
    ├── README.md
    └── codigo/
        ├── clientetcp.py
        ├── servidortcp.py
        └── imagenes/
            ├── 01_ip_debian.png
            ├── 02_servidor_esperando.png
            ├── 03_puerto_tcp.png
            ├── 05_servidor_recibiendo.png
            ├── Imagen pegada.png
            ├── codigo_cliente.png
            └── envio_cliente.png

## Código fuente

- [Código del servidor TCP](codigo/servidortcp.py)
- [Código del cliente TCP](codigo/clientetcp.py)

## Instalación y ejecución

No es necesario instalar librerías adicionales, ya que
socket forma parte de la biblioteca estándar de Python.

### Servidor - Debian

Desde la carpeta principal del repositorio ejecutamos:

```bash
cd codigo
python3 servidortcp.py
```

El servidor queda esperando conexiones en el puerto 12000.

### Cliente - Ubuntu

Configuramos la dirección IP y el puerto del servidor:

```python
serviNombre = '192.168.3.3'
serviPuerto = 12000
```

Desde la carpeta principal del repositorio ejecutamos:

```bash
cd codigo
python3 clientetcp.py
```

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

Se configura la dirección IP estática 192.168.3.3
en la interfaz de red enp0s3 del servidor Debian.

<p align="center">
  <img src="codigo/imagenes/01_ip_debian.png" width="800" alt="Configuración IP de Debian">
</p>

### 2. Inicio del servidor TCP

Ejecutamos el programa del servidor en Debian.
El servidor queda esperando conexiones de los clientes.

<p align="center">
  <img src="codigo/imagenes/02_servidor_esperando.png" width="800" alt="Servidor esperando conexiones">
</p>

### 3. Comprobación del puerto TCP

Comprobamos que el servidor está escuchando en el
puerto TCP 12000 mediante el siguiente comando:

```bash
sudo ss -tlnp | grep 12000
```

<p align="center">
  <img src="codigo/imagenes/03_puerto_tcp.png" width="800" alt="Comprobación del puerto TCP">
</p>

### 4. Código del cliente TCP

Configuramos el código del cliente en Ubuntu indicando
la dirección IP y el puerto del servidor Debian.

<p align="center">
  <img src="codigo/imagenes/codigo_cliente.png" width="800" alt="Código del cliente TCP">
</p>

### 5. Envío del mensaje desde Ubuntu

Ejecutamos el cliente TCP e introducimos un mensaje
para enviarlo al servidor Debian.

El resultado esperado es recibir el mismo mensaje
convertido a mayúsculas.

<p align="center">
  <img src="codigo/imagenes/envio_cliente.png" width="800" alt="Envío del mensaje desde Ubuntu">
</p>

### 6. Recepción del mensaje en Debian

En la terminal del servidor podemos observar el mensaje
recibido desde el cliente Ubuntu.

<p align="center">
  <img src="codigo/imagenes/05_servidor_recibiendo.png" width="800" alt="Servidor recibiendo el mensaje">
</p>

## Conclusión

Esta práctica permite comprender el funcionamiento de
las comunicaciones TCP mediante una aplicación sencilla
de arquitectura cliente-servidor.

También permite trabajar con la configuración de red,
los puertos y el tratamiento de cadenas en Python 3.

Para realizar la práctica se ha utilizado Debian como
servidor y Ubuntu como cliente, estableciendo una
comunicación mediante sockets TCP.

## Referencias

- [Documentación oficial de Python](https://docs.python.org/es/3/)
- [Documentación de sockets](https://docs.python.org/es/3/library/socket.html)
- [Guía de programación con sockets](https://docs.python.org/3/howto/sockets.html)
- [NetworkManager](https://networkmanager.dev/)

## Autores

- Abraham García Sánchez
- Pedro Manuel Herrera García

---

**Proyecto académico - Sistemas de Redes e Internet (SRI)**
