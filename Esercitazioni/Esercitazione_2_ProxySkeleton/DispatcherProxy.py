from Interface import Interface
import socket, time

class DispatcherProxy(Interface):
    def __init__(self, port):
        self.port = port
        self.host = 'localhost'
        self.buffer_size = 1024

    def deposita(self, id):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.connect((self.host, self.port))

        message = f'deposita {id}'
        sock.send(message.encode('utf-8'))

        print(f"[Proxy Deposita] - Messaggio inviato: {message}")

        risp = sock.recv(self.buffer_size)
        sock.close()
        return risp

    def preleva(self):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.connect((self.host, self.port))

        message = 'preleva'
        sock.send(message.encode('utf-8'))
        print(f"[Proxy Preleva] Messaggio inviato: {message}")

        risp = sock.recv(self.buffer_size)
        sock.close()
        return risp