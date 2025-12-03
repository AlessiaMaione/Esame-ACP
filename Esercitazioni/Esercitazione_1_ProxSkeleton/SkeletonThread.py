from threading import Thread, current_thread

class SkeletonThread(Thread):
    def __init__(self, conn, buf_size, thd_name, ref):
        super().__init__(name=thd_name)
        self.conn = conn
        self.buf_size = buf_size
        self.ref = ref

    def run(self):
        data = self.conn.recv(self.buf_size)
        message = data.decode('utf-8')
        
        print(f"[{current_thread().name}] Received: {data.decode('utf-8')}")

        service = message.split('-')[0]
        articolo = message.split('-')[1]

        result = None

        if service == 'deposita':
            id = message.split('-')[2]
            result = self.ref.deposita(articolo, id)

        elif service == 'preleva':
            result = self.ref.preleva(articolo)
        
        else:
            print(f"[{current_thread().name}] - Servizio ({service}) richiesto non disponibile")

        response = str(result)
        self.conn.send(response.encode('utf-8'))
        self.conn.close()