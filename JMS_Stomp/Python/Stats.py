import stomp, time
import multiprocessing as mp

dizionario = {}

def run_ticket(queue, mess):
    queue.put(mess)
    print(f"[Stats] - Inserito {mess} nella lista tickets")

def run_stats(queue):
    while True:
        artist = queue.get()
        if artist in dizionario:
            dizionario[artist] += 1
        else:
            dizionario[artist] = 1

    with open('stats.txt', 'a') as file:
        for key, value in dizionario:
            file.write('artist' + key + ' numero di biglietti venduti ' + value + '\n')    

class MyListener(stomp.ConnectionListener):
    def __init__(queue):
        self.queue = queue

    def on_message(self, frame):
        print(f"[Stats] - Ricevuto {frame.body} sul topic {frame.headers.get('destination')}")

        if frame.headers.get('destination') in '/topic/tickets':
            p = mp.Process(target=run_ticket, args=(self.queue, frame.body))
            p.start()
        elif frame.headers.get('destination') in '/topic/stats':
            if frame.body in 'sold':
                p = mp.Process(target=run_stats, args=(self.queue,))
                p.start()

if __name__ == '__main__':
    queue = mp.Queue(20)

    conn = stomp.Connection([('127.0.0.1', 61613)])
    conn.set_listener('', MyListener())

    conn.connect(wait=True)

    conn.subscribe(destination='/topic/tickets', id=1, ack='auto')
    conn.subscribe(destination='/topic/stats', id=2, ack='auto')

    while True:
        time.sleep(60)

    conn.disconnect()