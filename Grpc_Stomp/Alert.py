import multiprocessing as mp
import stomp, time

def run(temp):
    print("[Alert] - Ricevuta temperatura " + temp)

    with open('alerts.txt', 'a') as file:
        file.write("Temperatura: " + temp + '\n')

class MyListener(stomp.ConnectionListener):
    def on_message(self, frame):
        print(f"[Alert] - Ricevuto {frame.body}")
        p = mp.Process(target=run, args=(frame.body,))
        p.start()

if __name__ == '__main__':
    conn = stomp.Connection([('127.0.0.1', 61613)])
    conn.set_listener('', MyListener())

    conn.connect(wait = True)
    conn.subscribe(destination="/topic/alert", id='1', ack='auto')

    while True:
        time.sleep(60)

    conn.disconnect()