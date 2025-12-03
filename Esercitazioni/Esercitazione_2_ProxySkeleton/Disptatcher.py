from DispatcherProxy import DispatcherProxy
import multiprocessing as mp
import stomp, time, sys

class SkeletonProcess(mp.Process):
    def __init__(self, conn, proxy, mess):
        mp.Process.__init__(self)
        self.conn = conn
        self.proxy = proxy
        self.mess = mess

    def run(self):
        print(f"Connection STOMP {self.conn}")

        richiesta = self.mess.split('-')[0]

        if richiesta == 'deposita':
            id = self.mess.split('-')[1]
            result = self.proxy.deposita(id)
            self.conn.send('/queue/response', result)

        elif richiesta == 'preleva':
            result = self.proxy.preleva()
            self.conn.send('/queue/response', result)

        else:
            print(f"Richiesta di {richiesta} non disponibile")

        

class MyListener(stomp.ConnectionListener):
    def __init__(self, conn, port):
        self.conn = conn
        self.port = port

    def on_message(self, frame):
        print(f"[Dispatcher] Richiesta ricevuta {frame.body}")

        proxy = DispatcherProxy(int(self.port))

        p = SkeletonProcess(conn, proxy, frame.body)
        p.start()

if __name__ == '__main__':
    try:
        PORT = sys.argv[1]
    except IndexError:
        print("Porto non valido")
        sys.exit(-1)

    conn = stomp.Connection([('127.0.0.1', 61613)])
    conn.set_listener('', MyListener(conn, PORT))

    conn.connect(wait = True)

    conn.subscribe('/queue/request', id = 1, ack= 'auto')

    print("[Dispatcher] - In attesa...")

    while True:
        time.sleep(60)

    