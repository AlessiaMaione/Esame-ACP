from PrinterSkeleton import PrinterSkeleton
import multiprocessing as mp
import stomp


def prod_run(Skeleton, message):
    Skeleton.queue.put(message)
    print (f"[Produttore] - Prodotto {message}")

def cons_run(Skeleton):
    while True:
        mess = Skeleton.queue.get()
        print(f"[Consumatore] - Consumato {mess}")
        conn = stomp.Connection([('127.0.0.1', 61613)])

        conn.connect(wait=True)

        tipo = mess.split('-')[1]
        if tipo in 'color':
            conn.send('/queue/color', mess)
        elif tipo in 'bw' or 'gs':
            conn.send('/queue/bw', mess)
        else:
            print(f"[Consumatore] - Tipo non valido")

    conn.disconnect()

class PrinterImpl (PrinterSkeleton):
    def __init__(self, host, port, queue=mp.Queue(4)):
        super().__init__(host, port)
        self.queue = queue
        cons = mp.Process(target=cons_run, args=(self,))
        cons.start()

    def print(self, pathFile, tipo):
        message = f"{pathFile}.{tipo}"

        prod = mp.Process(target=prod_run, args=(self,message))
        prod.start()


