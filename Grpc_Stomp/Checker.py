import grpc, Sensor_pb2, Sensor_pb2_grpc
from concurrent import futures
import multiprocessing as mp
import stomp, sys

class CheckerImpl(Sensor_pb2_grpc.SensorServicer):
    def __init__(self, queue, lock, conn, soglia):
        self.queue = queue
        self.lock = lock
        self.conn = conn
        self.soglia = soglia
    
    def Stream_temp(self, request, context):
        for req in request:
            self.queue.put(req.temperatura)
            if(req.temperatura<=self.soglia):
                response = Sensor_pb2.StringMessage(risposta="Normal")
            else:
                conn.send("/topic/alert", str(req.temperatura))
                print(f"[Checker] - Temperatura inviata {str(req.temperatura)}")
                response = Sensor_pb2.StringMessage(risposta="Alert")
            yield response
    
    def get_average(self, request, context):
        self.lock.acquire()
        somma = 0
        media = 0

        while not self.queue.empty():
            temp = self.queue.get()
            somma +=  1
            media += temp

        if somma == 0:
            media = 0
        else:
            media = media/somma
        
        print("[Checker] - Media calcolata: " +str(media))
        self.lock.release()

        return Sensor_pb2.Media(mean=media)


if __name__ == '__main__':
    try:
        soglia = int(sys.argv[1])
    except (IndexError, ValueError):
        print("Inserire valore di soglia valido")
        sys.exit(-1)

    queue = mp.Queue(5)
    lock = mp.Lock()
    
    conn = stomp.Connection([('127.0.0.1', 61613)])
    conn.connect(wait=True)

    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10), options=(('grpc.so_reuseport', 0),))
    Sensor_pb2_grpc.add_SensorServicer_to_server(CheckerImpl(queue, lock, conn, soglia), server)

    port = 0
    port = server.add_insecure_port('[::]:' + str(port))

    print("[Checker] - In ascolto sul porto " + str(port))

    server.start()
    server.wait_for_termination()