from Interface import Interface
import socket, sys
import multiprocessing as mp

def proc_fun(c, service):
    data = c.recv(1024).decode('utf-8')

    if data == 'preleva':
        result = service.preleva()
   
    elif data == 'deposita':
        id = str(data.decode()).split('-')[1]
        result = service.deposita(id)
    
    else:
        print(f"[{service}] Servizio richiesto non disponibile")

    c.send(str(result).encode())
    c.close()

class ServerSkeleton(Interface):
    def __init__(self, host, port, queue):
        self.host = host
        self.port = port
        self.queue = queue


    def deposita(self, id):
        pass

    def preleva(self):
        pass
    
    def run_skeleton(self):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.bind((self.host, self.port))

        sock.listen(10)
        print("In ascolto....")

        while True:
            conn, addr = sock.accept()
            p = mp.Process(target=proc_fun, args=(conn, self))
            p.start()
        sock.close()