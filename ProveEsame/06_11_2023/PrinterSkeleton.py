from IPrinter import IPrinter
import socket

class PrinterSkelton(IPrinter):
    def __init__(self, host, port):
        self.host = host
        self.port = port

    def print(self, pathFile, tipo):
        pass

    def run_skeleton(self):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.bind((self.host, int(self.port)))

        print("[Skeleton] - In ascolto sul porto " + str(self.port))

        s.listen(10)

        while True:
            conn, addr = s.accept()

            mess = conn.recv(1024).decode('utf-8')
            
            path = mess.split('-')[0]
            tipo = mess.split('-')[1]

            print(f"[Skeleton] - Ricevuto {mess}")

            response = path + tipo

            conn.send(response.encode('utf-8'))
            conn.close()

        s.close()