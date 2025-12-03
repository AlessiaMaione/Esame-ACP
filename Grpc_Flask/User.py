import grpc, Manager_pb2, Manager_pb2_grpc
import threading as thd
import random, sys

operazioni = ['Buy', 'Sell']


def run_thd(mess, i):
    op = operazioni[random.randint(0, 1)]

    if op == 'Buy':
        mess.buy(Manager_pb2.Empty())
    else:
        serial_number = random.randint(1, 100)
        mess.sell(Manager_pb2.Laptop(serial_number=serial_number))

def run(port):
    channel = grpc.insecure_channel("localhost:" + str(port))

    stub = Manager_pb2_grpc.ManagerStub(channel)

    threads = []

    for i in range(10):
        t = thd.Thread(target=run_thd, args=(stub, i))
        t.start()
        threads.append(t)

    for thread in threads:
        thread.join()

if __name__ == '__main__':
    try:
        PORT = sys.argv[1]
    except IndexError:
        print("Inserire porto valido")
        sys.exit(-1)

    run(int(PORT))