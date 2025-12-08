'''Stats. Componente Python che implementa la ricezione asincrona STOMP sul topic tickets e 
sul topic stats. Alla ricezione di un TextMessage sul topic tickets, il componente avvia un 
nuovo processo che inserisce la stringa presente nel messaggio in una coda (process-safe e che 
implementi il problema del produttore/consumatore). Alla ricezione di un TextMessage sul topic 
stats, il componente verifica che la stringa nel messaggio sia pari a Sold. In caso affermativo, 
avvia un nuovo processo che svuota la coda, e costruisce un dizionario dove per ogni artista 
(chiave del dizionario) è memorizzato il numero di biglietti venduti (valore del dizionario). N.B.: 
il numero di biglietti venduti può essere ottenuto contando quante volte il nome di un artista 
appare nella coda. Dopo aver costruito il dizionario, il processo scrive su un file (stats.txt) il 
contenuto del dizionario (ogni riga deve contenere il nome dell’artista ed il numero di biglietti 
venduti per quell’artista). '''

import multiprocessing as mp
import stomp, time

dict = {}

def run_tickets(mess, queue):
    queue.put(mess)
    print("[Tikcets] - Messo in coda " + mess)

def run_stats(queue):
    while not queue.empty():
        artist = queue.get()
        print("[Stats] - Prelevato " + artist)

        if artist in dict:
            dict[artist] += 1
        else:
            dict[artist] = 1

        with open ("stats.txt", 'a') as file:
            for key, value in dict.items():
                file.write("Artist " + key + " biglietti ventuti " + value)
            



class MyListener(stomp.ConnectionListener):
    def __init__(self, conn, queue):
        self.conn = conn
        self.queue = queue

    def on_message(self, frame):
        print("[Stats] - Ricevuto " + frame.body)

        if frame.header.get("destination") in '/topic/stats':
            if frame.body == 'sold':
                s = mp.Process(target=run_stats, args=(self.queue,))
                s.start()

        elif frame.header.get("destination") in '/topic/tickets':
            t = mp.Process(target=run_tickets, args=(frame.body, self.queue,))
            t.start()

if __name__ == '__main__':

    q = mp.Queue(5)
    conn = stomp.Connection([('127.0.0.1', 61613)])
    conn.set_listener('', MyListener(conn, q))

    conn.connect(wait=True)

    conn.subscribe(destination='/topic/stats', id=1, ack="auto")
    conn.subscribe(destination='/topic/tickets', id=2, ack="auto")

    while True:
        time.sleep(60)

    conn.disconnect()