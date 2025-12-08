'''Printer Server. Fornisce l’interfaccia IPrinter e il relativo metodo void print( String, String ). Il metodo
print avvia un processo produttore, il quale inserisce in una coda (process-safe e che implementi il
problema del produttore/consumatore) una stringa che concatena sia la stringa del parametro pathFile
che il parametro tipo (ad es., /user/file_10.txt-bw). I dati inseriti dalla coda, sono consumati da
un processo consumatore avviato al lancio del Printer Server. Quando un nuovo dato è disponibile nella
coda, il processo consumatore, preleva la stringa e la inserisce in un messaggio STOMP. Il messaggio
viene scritto nella STOMP Queue color se il messaggio contiene il tipo pari a color, nella STOMP
Queue bw negli altri casi.'''

from PrinterSkeleton import PrinterSkelton
import multiprocessing as mp
import sys, stomp, time

def run_prod(queue, mess):
    queue.put(mess)
    print("[Server Produttore] - Prodotto " + mess)

def run_cons(queue):
    conn = stomp.Connection([('127.0.0.1', 61613)])
    conn.connect(wait=True)

    while True:
        mess = queue.get()
        print("[Server Consumatore] - Prelevato " + mess)
        
        tipo = mess.split('-')[1]
        
        if tipo == 'color':
            conn.send('/queue/color', mess)
            
        elif tipo == 'bw' or tipo == 'gs':
            conn.send('/queue/bw', mess)
            
        else:
            print("[Server] - Tipo non riconosciuto")

class PrinterServer(PrinterSkelton):
    def __init__(self, host, port, queue):
        super().__init__(host, port)
        self.queue = queue
        
        cons = mp.Process(target=run_cons, args=(self.queue,))
        cons.start()

    def print(self, pathFile, tipo):
        message = pathFile + '-' + tipo
        prod = mp.Process(target=run_prod, args=(q, message,))
        prod.start()
    


HOST = 'localhost'

if __name__ == '__main__':
    try:
        PORT = int(sys.argv[1])
    except IndexError:
        print("Inserire porto valido")
        sys.exit(-1)

    q = mp.Queue(4)

    server = PrinterServer(HOST, PORT, q)
    server.run_skeleton()        