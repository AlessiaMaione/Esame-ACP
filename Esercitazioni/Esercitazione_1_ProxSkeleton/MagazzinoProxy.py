from IMagazzino import IMagazzino
import socket

class MagazzinoProxy(IMagazzino):
    def __init__(self, host, port):
        self.host = host
        self.port = port
        self.buf_size = 1024
    
    def deposita(self, articolo, id):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.connect((self.host, self.port))

        message = f'deposita - {articolo} - {str(id)}'
        print("[Magazzino Proxy] - Send Request", message)
        
        sock.send(message.encode('utf-8'))

        response = sock.recv(self.buf_size)
        print(f"[Magazzino Proxy] - Response {response.decode('utf-8')}")

    def preleva(self, articolo):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.connect((self.host, self.port))

        message = f'preleva - {articolo}'
        sock.send(message.encode('utf-8'))

        response = sock.recv(self.buf_size)
        print(f"[Magazzino Proxy] - Response: {response.decode('utf-8')}")
