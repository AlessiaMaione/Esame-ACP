'''Alert Dashboard. E' un client STOMP che  in attesa asincrona sul topic alert. Alla ricezione di un nuovo
frame STOMP su tale topic, la dashboard avvia un nuovo processo che stampa a video la temperatura, e scrive sul file
alerts.txt (in modalità append) il valore di temperatura'''

import multiprocessing as mp
import stomp, time

def run(mess):
    with open ('alerts.txt', 'a') as file:
        file.write('Temperatura: ' + mess + '\n') 

class MyListener(stomp.ConnectionListener):
    def __init__(self, conn):
        self.conn = conn

    def on_message(self, frame):
        print(f"[Alert Dashboard] - Ricevuto {frame.body}")

        p = mp.Process(target=run, args=(frame.body,))
        p.start()

if __name__ == '__main__':
    conn = stomp.Connection([('127.0.0.1', 61613)])
    conn.set_listener('', MyListener(conn))

    conn.connect(wait=True)
    conn.subscribe(destination='/topic/alert', id=1, ack="auto")

    while True:
        time.sleep(60)
    conn.disconnect()