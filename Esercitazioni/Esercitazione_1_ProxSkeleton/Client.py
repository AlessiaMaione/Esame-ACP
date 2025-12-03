from threading import Thread, current_thread
from MagazzinoProxy import MagazzinoProxy
import sys, random, time

def thread_fun(service, host, port, num_reqs):
    waiting_time = random.randint(2, 4)
    time.sleep(waiting_time)

    proxy = MagazzinoProxy(host, port)

    for i in range(num_reqs):
        art = random.randint(0,1)

        if art == 0:
            articolo = 'laptop'
        else:
            articolo = 'smartphone'
        
        if service == 'deposita':
            id = random.randint(0,100)
            result = proxy.deposita(articolo, id)
            print(f"[{current_thread().name}] Depositato: {id}. {articolo}")

            if not result:
                print(f"[{current_thread().name}] Request failed!")
            else:
                print(f"[{current_thread().name}] Request succeed!")

        elif service == 'preleva':
            result = proxy.preleva(articolo)
            print(f"[{current_thread().name}] - Prelevato {articolo}")

            if result == -1:
                print(f"[{current_thread().name}] Request failed!")
            else:
                print(f"[{current_thread().name}] Response succeed. ID={str(result)}")


if __name__ == '__main__':
    NUM_REQS_THREADS = 3
    NUM_THREADS = 5
    HOST = 'localhost'

    try:
        service = sys.argv[1]
        PORT = int(sys.argv[2])
    except IndexError:
        print("Inserire port valido o il servizio")
        sys.exit(-1)

    threads = []
    for i in range(NUM_THREADS):
        t = Thread(target=thread_fun, args=(service, HOST, PORT, NUM_REQS_THREADS), name="client Threads " + str(i))
        threads.append(t)
        t.start()

    for i in range(NUM_THREADS):
        threads.pop().join()