from multiprocessing import Process
import service_pb2, service_pb2_grpc
import sys, time, stomp, grpc

def proc_fun(port, mess):
    request = mess.split('-')[0]

    conn = stomp.Connection([('127.0.0.1', 61613)])
    conn.connect(wait = True)

    channel = grpc.insecure_channel('localhost' + str(port))
    stub = service_pb2_grpc.ServiceStub(channel)

    if request == 'deposita':
        id = mess.split('-')[1]
        prod = mess.split('-')[2]
        result = stub.Deposita(service_pb2.Item(id=int(id), product = prod))
        print(f"[Dispatcher] - Response {result}")
        conn.send('/queue/response', result.value)

    elif request == 'preleva':
        result = stub.Preleva(service_pb2.Empty())
        print(f"[Dispatcher] Response {str(result)}")
        conn.send('/queue/response', str(result.id) + '-' + result.product)

    elif request == 'svuota':
        result = stub.svuota(service_pb2.Empty())
        print(f"[Dispatcher] - Svuotamento... {str(result)}")
        conn.send('/queue/response', str(result.id) + '-' + result.product)

    else:
        print("[Dispatcher] Servizio richiesto non disponibile")




class MyListener(stomp.ConnectionListener):
    def __init__(self, port):
        self.port = port
    
    def on_message(self, frame):
        print(f"[Dispatcher] - Richiesta ricevuta {frame.body}")

        p = Process(target=proc_fun, args=(self.port, frame.body))
        p.start()

if __name__ == '__main__':
    try:
        PORT = sys.argv[1]
    except IndexError:
        print("Inserire porto valido")

    conn = stomp.Connection([('127.0.0.1', 61613)])
    conn.set_listener('', MyListener(PORT))

    conn.connect(wait=True)
    conn.subscribe(destination='/queque/request', id=1, ack='auto')

    print("[Dispatcher] In attesa...")

    while True:
        time.sleep(60)
    conn.disconnect()