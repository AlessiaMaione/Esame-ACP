'''Product Manager. E’ un server gRPC che espone i metodi sell e buy.
Il metodo sell inserisce l’ID nella coda laptop_queue. Il metodo buy consuma un prodotto dalla coda laptop_quque.
N.B: E’ necessario utilizzare una lista per implementare la coda, prevedendo i meccanismi di sincronizzazione per il
problema produttore/consumatore; la coda ha dimensione pari a 5. Prima di ritornare, i metodi sell e buy
generano un richiesta di tipo POST verso l’History Server, inserendo nel body il tipo di operazione
effettuata (cioè sell o buy) ed il serial_number del laptop, in formato json, e.g., {"operation":"sell",
“serial_number”:10}, attendendo la risposta prima di ritornare. Il metodo buy ritorna al chiamante l’ID
del prodotto estratto dalla coda, mentre il metodo sell un semplice ack (valore booleano).'''

import grpc, Manager_pb2, Manager_pb2_grpc
from concurrent import futures
from threading import Lock, Condition
import time, requests

laptop_queue = []
queue_size = 5

lock = Lock()
cv_prod = Condition(lock=lock)
cv_cons = Condition(lock=lock)

URL = "http://localhost:5000/update_history"

class ProductManager(Manager_pb2_grpc.ManagerServicer):
    def buy(self, request, context):
        with cv_cons:
            while len(laptop_queue) == 0:
                print("[BUY] - Non ci sono prodotti in vendita")
                cv_cons.wait()
            
            laptop = laptop_queue.pop(0)
            print("[Product Manager BUY] - Venduto " + str(laptop))
            cv_prod.notify()

        payload = {
            'operation' : 'buy',
            'serial_number' : laptop
        }
        
        try:
            requests.post(URL, json=payload)
            
        except Exception as e:
            print("[Product Manager BUY] - Errore " + str(e))
        
        return Manager_pb2.Prodotto(id=laptop)

    def sell(self, request, context):
        with cv_prod:
            while len(laptop_queue) == queue_size:
                print("[SELL] - Limite di prodotti in vendita raggiunto")
                cv_prod.wait()
            
            laptop_queue.append(request.serial_number)
            print("[Product Manager SELL] - Messo in vendita " + str(request.serial_number))
            cv_cons.notify()

        payload = {
            'operation' : 'sell',
            'serial_number' : request.serial_number
        }

        try:
            request.post(URL, json=payload)
        except Exception as e:
            print("[Product Manager SELL] - Errore " +str(e))

        return Manager_pb2.Empty()


if __name__ == '__main__':

    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10), options=(('grpc.so_reuseport', 0),))
    Manager_pb2_grpc.add_ManagerServicer_to_server(ProductManager(), server)

    port = server.add_insecure_port('[::]:' + str(0))
    print("[Product Manager] - In ascolto sul port " +str(port))

    server.start()
    server.wait_for_termination()
