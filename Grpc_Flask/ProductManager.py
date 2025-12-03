import grpc, Manager_pb2, Manager_pb2_grpc
from threading import Lock, Condition
from concurrent import futures
import requests, time

lock = Lock()
cv_prod = Condition(lock=lock)
cv_cons = Condition(lock=lock)

laptop_queue = []
queue_size = 5

path = "http://localhost:5000/update_history"

class ProductManager(Manager_pb2_grpc.ManagerServicer):
    def buy(self, request, context):
        with cv_cons:
            while len(laptop_queue) == 0:
                cv_cons.wait()
            laptop = laptop_queue.pop(0)
            print(f"[Buy] - Comprato laptop: {laptop}")
            time.sleep(1)
            cv_prod.notify()

            risposta = {
                "Operazione" : "Buy",
                "Serial Number" : laptop
            }

            requests.post(path, json=risposta)

        return Manager_pb2.Laptop(serial_number=laptop)

    def sell(self, request, context):
        with cv_prod:
            while len(laptop_queue) == queue_size:
                cv_prod.wait()
            laptop_queue.append(request.serial_number)
            print(f"[Sell] - Messo in vendita laptop: {request.serial_number}")
            time.sleep(1)
            cv_cons.notify()

            risposta = {
                "Operazione" : "Sell",
                "Serial Number" : request.serial_number
            }

            requests.post(path, json=risposta)

        return Manager_pb2.Empty()


if __name__ == '__main__':

    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10), options=(('grpc.so_reuseport', 0),))
    Manager_pb2_grpc.add_ManagerServicer_to_server(ProductManager(), server)

    port = 0
    port = server.add_insecure_port('[::]:' + str(port))

    print("[Product Manager] - In ascolto sul porto " + str(port))

    server.start()
    server.wait_for_termination()
    
