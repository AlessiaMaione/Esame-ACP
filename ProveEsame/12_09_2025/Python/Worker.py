''' Worker. E' un componente Python che gestisce due code (coda del modulo
multiprocess/multiprocessing) di dimensione 5, una per ogni topic (gpu e rt). All'avvio il worker crea
2 processi uno per ogni topic. Ogni processo implementa la ricezione asincrona STOMP su uno dei
topic. Alla ricezione di un messaggio... se deploy inserisce... se stop_all avvia un nuovo processo
che svuota la coda... '''


import stomp
import time
import multiprocess as mp # O multiprocessing

# Funzione processo svuota coda
def clean_queue_process(queue, name):
    print(f"[Cleaner {name}] Svuotamento coda...")
    while not queue.empty():
        try:
            mess = queue.get_nowait()
            print(f"[Cleaner {name}] Rimosso: {mess}")
        except:
            break

class GPUListener(stomp.ConnectionListener):
    def __init__(self, queueGPU):
        self.queueGPU = queueGPU

    def on_message(self, frame):
        print(f"[GPU] Ricevuto: {frame.body}")
        parts = frame.body.split("-")
        operazione = parts[0]
        
        if operazione == "deploy":
            # deploy-id-name
            if len(parts) >= 3:
                mess = f"{parts[1]}-{parts[2]}"
                try:
                    self.queueGPU.put(mess, block=False)
                    print(f"[GPU] Inserito {mess} in coda")
                except:
                    print("[GPU] Coda piena!")
        
        elif operazione == "stop_all":
            # Nuovo processo per svuotare
            p = mp.Process(target=clean_queue_process, args=(self.queueGPU, "GPU"))
            p.start()

class RTListener(stomp.ConnectionListener):
    def __init__(self, queueRT):
        self.queueRT = queueRT

    def on_message(self, frame):
        print(f"[RT] Ricevuto: {frame.body}")
        parts = frame.body.split("-")
        operazione = parts[0]
        
        if operazione == "deploy":
            if len(parts) >= 3:
                mess = f"{parts[1]}-{parts[2]}"
                try:
                    self.queueRT.put(mess, block=False)
                    print(f"[RT] Inserito {mess} in coda")
                except:
                    print("[RT] Coda piena!")
        
        elif operazione == "stop_all":
            p = mp.Process(target=clean_queue_process, args=(self.queueRT, "RT"))
            p.start()

def gpu_function(queueGPU):
    conn = stomp.Connection([("127.0.0.1", 61613)], auto_content_length=False)
    conn.set_listener('', GPUListener(queueGPU))
    conn.connect(wait=True)
    conn.subscribe(destination="/topic/gpu", id="1", ack="auto")
    
    while True:
        time.sleep(60)
    conn.disconnect()

def rt_function(queueRT):
    conn = stomp.Connection([("127.0.0.1", 61613)], auto_content_length=False)
    conn.set_listener('', RTListener(queueRT))
    conn.connect(wait=True)
    conn.subscribe(destination="/topic/rt", id="2", ack="auto")
    
    while True:
        time.sleep(60)
    conn.disconnect()

if __name__ == "__main__":
    queueGPU = mp.Queue(5)
    queueRT = mp.Queue(5)

    p1 = mp.Process(target=gpu_function, args=(queueGPU,))
    p1.start()
    
    p2 = mp.Process(target=rt_function, args=(queueRT, ))
    p2.start()
    
    p1.join()
    p2.join()