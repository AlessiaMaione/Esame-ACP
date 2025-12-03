from abc import ABC, abstractmethod
from InterfacePrinter import InterfacePrinter
import socket

class PrinterSkeleton(InterfacePrinter, ABC):
    def __init__(self, host, port):
        self.port = port
        self.host = host

    @abstractmethod
    def print(self, pathFile, tipo):
        pass

    def run_Skeleton(self):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.bind((self.host, int(self.port)))
        print(f"[Skeleton] - In ascolto sul porto {str(self.port)}")

        sock.listen(10)

        while True:
            conn, addr = sock.accept()

            mess = conn.recv(1024).decode('utf-8')
            path = mess.split('-')[0]
            tipo = mess.split('-')[1]

            print(f"[Skeleton] - Messaggio ricevuto {path}.{tipo}")
            self.print(path, tipo)

            response = 'ACK'
            conn.send(response.encode('utf-8'))

            conn.close()
        sock.close()