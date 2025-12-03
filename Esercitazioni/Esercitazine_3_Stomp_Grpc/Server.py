from concurrent import futures
import service_pb2, service_pb2_grpc
import multiprocessing as mp
import sys, grpc


class ServerImpl(service_pb2_grpc.ServiceServicer):
    def __init__(self, queue, lock_p, lock_c):
        self.queue = queue
        self.lock_p = lock_p
        self.lock_c = lock_c

    def Deposita(self, request, context):
        with self.lock_p.acquire():
            self.queue.put([request.id, request.product])
            print(f"[Server] - Depositato: {str(request.id)}. {request.product}")

        return service_pb2.StringMessage("deposited")
    
    def Preleva(self, request, context):
        with self.lock_c.acquire():
            result = self.queue.get()
            print(f"[Server] Prelevato {str(result[0])}. {result[1]}")
        
        return service_pb2.Item(id=result[0], product=resul[1])

    def svuota(self, request, context):
        print("[Server] - Svuotamento....")

        self.lock_p.acquire()
        self.lock_c.acquire()

        while not self.queue.empty():
            result = self.queue.get()
            print(f"[Server] Prelevato {str(result[0])}. {result[1]}")
        
            yield service_pb2.Item(id=result[0], product=result[1])

        self.lock_c.release()
        self.lock_p.release()


if __name__ == '__main__':
    q = mp.Queue(5)
    lock_p = mp.Lock()
    lock_c = mp.Lock()

    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10), options=(('grpc.so_reuseport', 0),))
    service_pb2_grpc.add_ServiceServicer_to_server(ServerImpl(q, lock_p, lock_p), server)

    port = 0
    port = server.add_insecure_port('[::]:' + str(port))
    print(f"[Sever]- In acolto sul porto {str(port)}")

    server.start()
    print("[Server] - Avviato")
    server.wait_for_termination()