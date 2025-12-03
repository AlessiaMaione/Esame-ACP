import multiprocessing as mp
import stomp, time

class GPUListener(stomp.ConnectionListener):
    def __init__(self, queueGPU):
        self.queueGPU = queueGPU

    def on_message(self, frame):
        print(f"[GPU Listener] - Ricevuto {frame.body}")
        op = frame.body.split('-')[0]

        if op == 'deploy':
            id = frame.body('-')[1]
            name = frame.body('-')[2]
            mess = f'{id} - {name}'

            self.queueGPU.put(mess)
            print(f"[GPU] - Inserito {mess} nella coda GPU")

        elif op == 'stop_all':
            while not self.queueGPU.empty():
                mess = self.queueGPU.get()
                print(f"[GPU] - Prelevato {mess}")
        
        else:
            print("[GPU] - Operazione non riconosciuta")

def GPU_fun(queueGPU):
    conn = stomp.Connection([('127.0.0.1', 61613)])
    conn.set_listener('', GPUListener(queueGPU))

    conn.connect(wait=True)
    conn.subscribe(destination="/topic/gpu", id=1, ack='auto')

    while (True):
        time.sleep(60)
    conn.disconnect()

class RTListener(stomp.ConnectionListener):
    def __init__(self, queueRT):
        self.queueRT = queueRT

    def on_message(self, frame):
        print(f"[RT Listener] - Ricevuto {frame.body}")

        op = frame.body.split('-')[0]
        if op == 'deploy':
            id = frame.body.split('-')[1]
            name = frame.body.split('-')[2]

            mess = f'{id} - {name}'
            self.queueRT.put(mess)
            print(f"[RT] - Inserito {mess} nella coda Real Time")

        elif op == 'stop_all':
            while not self.queueRT.empty():
                mess = self.queueRT.get()
                print(f"[Real Time] - Prelevato {mess}")

def rt_fun(queueRT):
    conn = stomp.Connection([('127.0.0.1', 61613)])
    conn.set_listener('', RTListener(queueRT))

    conn.connect(wait= True)
    conn.subscribe(destination="topic/rt", id=2, ack='auto')

    while True:
        time.sleep(60)
    conn.disconnect()

if __name__ == '__main__':
    queueGPU = mp.Queue(5)
    queueRT = mp.Queue(5)

    pGPU = mp.Process(target=GPU_fun, args=(queueGPU,))
    pGPU.start()

    pRT = mp.Process(target=rt_fun, args=(queueRT,))
    pRT.start()