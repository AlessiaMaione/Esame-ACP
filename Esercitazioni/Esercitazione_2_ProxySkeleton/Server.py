from ServerSkeleton import ServerSkeleton
import multiprocessing as mp
import sys

class ServerImpl(ServerSkeleton):
    def deposita(self, id):
        self.queue.put(int(id))
        print(f"[Server Impl] - Elemento prelevato {id}")

        return "deposited"

    def preleva(self):
        self.queue.get()
        print(f"[Serlver Impl] - Elemento prelevato {result}")
        
        return result

HOST = 'localhost'

if __name__ == '__main__':
    try:
        PORT = int(sys.argv[1])
    except IndexError:
        print("Specificare porto valido")

    q = mp.Queue(5)
    Server = ServerImpl(HOST, PORT, q)
    Server.run_skeleton()