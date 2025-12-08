'''Checker. E' un server gRPC e client STOMP, che riceve le richieste da Sensor.
Per ogni invocazione di stream_temp, Checker inserisce i singoli valori ricevuti in una Queue (coda del modulo multiprocessing)
di dimensione 5, e li analizza: per ogni valore che supera una determinata soglia (fornita da terminale),
Checker crea un frame STOMP nel quale inserisce il valore di temperatura, e lo invia sul topic STOMP alert e ritrona
al chiamante la string ALERT; in caso contrario (cioè valori al di sotto o uguali alla soglia), Checker ritorna
al chiamante la stringa NORMAL.'''

import multiprocessing as mp
from concurrent import futures
import grpc, Checker_pb2, Checker_pb2_grpc
import stomp, time, sys

class Checker(Checker_pb2_grpc.CheckerServicer):
    def __init__(self, conn, queue, lock, soglia):
        self.conn = conn
        self.queue = queue
        self.lock = lock
        self.soglia = soglia

    def Stream_Temp(self, request, context):
        for req in request:
            self.queue.put(req.temperatura)

            if req.temperatura <= self.soglia:
                response = Checker_pb2.StringMessage(message="NORMAL")
                print(f"[Checker] - Temperatura {req.temperatura}")
            else:
                response = Checker_pb2.StringMessage(message='ALERT')
                self.conn.send("/topic/alert", str(response.message))
                print(f"[Checker] - Temperatura {req.temperatura}")

            return response

    '''Per ogni invocazione de get_average, Checker svuota la coda (attenzione ai potenziali problemi
    di concorrenza), calcola la media dei valori di temperatura, e ritorna la media calcolata al chiamante.'''
    def get_Average(self, request, context):
        with self.lock:
            elem = 0
            media = 0

            while not self.queue.empty():
                temp = self.queue.get()
                elem +=1
                media += temp

                if elem == 0:
                    media = 0
                else:
                    media = media/elem

                print("[Checker] - La media è " + str(media))

        return Checker_pb2.Media(media=media) 


if __name__ == '__main__':
    try:
        SOGLIA = sys.argv[1]
    except IndexError:
        print("Inserire una soglia")
        sys.exit(-1)

    q = mp.Queue(5)
    lock = mp.Lock()

    conn = stomp.Connection([('127.0.0.1', 61613)])
    conn.connect(wait=True)

    server = grpc.server(futures.ThreadPoolExecutor(max_workers = 10), options=(('grpc.so_reuseport', 0),))
    Checker_pb2_grpc.add_CheckerServicer_to_server(Checker(conn, q, lock, int(SOGLIA)),server)

    port = server.add_insecure_port('[::]:' + str(0))
    print("[Checker] - Server in ascolto sul port " + str(port))

    server.start()
    server.wait_for_termination()