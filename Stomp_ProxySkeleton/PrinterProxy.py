from InterfacePrinter import InterfacePrinter
import socket


class PrinterProxy(InterfacePrinter):
    def __init__(self, port, host):
        self.port = port
        self.host = host

    def print(self, pathFile, tipo):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.connect((self.host, int(self.port)))

        message =f'{pathFile} - {tipo}'
        sock.send(message.encode('utf-8'))

        response = sock.recv(1024)

        print(f"[Proxy] - {response.decode('utf-8')}")

        sock.close()