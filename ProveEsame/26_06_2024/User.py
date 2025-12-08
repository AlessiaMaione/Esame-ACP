'''User. E’ un client utilizzato per richieste di acquisto/vendita verso il Product Manager. L'invio di una
richiesta di acquisto consiste nella invocazione del metodo buy( ), che non prevede parametri. L'invio di
una richiesta di vendita consiste nella invocazione del metodo sell(int). La richiesta è caratterizzata dal
serial_number (int) che identifica il laptop da vendere. User avvia 10 thread: ogni thread genera o una
richiesta di vendita, invocando il metodo sell e generando casualmente il serial_number del laptop
(intero tra 1 e 100), oppure una richiesta di acquisto invocando il metodo buy.'''

import grpc, Manager_pb2, Manager_pb2_grpc
import threading as thd
import random, sys, time

operazioni = ['sell', 'buy']

def run(stub, i):
    operazione = operazioni[random.randint(0,1)]

    if operazione == 'sell':
        serial_number = random.randint(0, 100)
        stub.sell(Manager_pb2.Laptop(serial_number=serial_number))
        print("[User Sell] - Messo in vendita Laptop " + str(serial_number))

    else:
        laptop = stub.buy(Manager_pb2.Empty())
        print("[User Buy] - Venduto laptop " + str(laptop.id))

if __name__ == '__main__':
    try:
        PORT = sys.argv[1]
    except IndexError:
        print("Inserire numero porto")
        sys.exit(-1)

    channel = grpc.insecure_channel('localhost:' +str(PORT))
    stub = Manager_pb2_grpc.ManagerStub(channel)

    threads = []

    for i in range (10):
        time.sleep(1)
        t = thd.Thread(target=run, args=(stub, i))
        t.start()
        threads.append(t)

    for thread in threads:
        thread.join()

    channel.close()
    
