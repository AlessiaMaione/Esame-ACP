from IPrinter import IPrinter
import socket

class PrinterProxy(IPrinter):
    def __init__(self, host, port):
        self.host = host
        self.port = port

    def print(self, pathFile, tipo):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect((self.host, int(self.port)))

        message = f'{pathFile}-{tipo}'

        s.send(message.encode('utf-8'))

        print(f"[Proxy] - Invio {message}")

        response = s.recv(1024).decode('utf-8')

        print(f"[Proxy] - Response {response}")

        s.close()