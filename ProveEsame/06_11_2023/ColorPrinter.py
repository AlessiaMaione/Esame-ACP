'''Color Printer. Implementa la ricezione sulla STOMP Queue color e prevede come parametro di avvio 
(da terminale) una stringa tra doc o txt. Alla ricezione di ciascun messaggio, il listener STOMP di Color 
Printer estrae il contenuto del messaggio, se esso contiene la stringa ricevuta in input, allora scrive il 
contenuto del messaggio sul file color.txt (oltre che visualizzarla a video). '''

import stomp, sys, time

class MyListener(stomp.ConnectionListener):
    def __init__(self, conn, estensione):
        self.conn = conn
        self.estensione = estensione

    def on_message(self, frame):
        print(f"[Color Printer] - Ricevuto {frame.body}")

        pathFile = frame.body.split('-')[0]
        est = pathFile.split('.')[1]

        if  est == self.estensione:
            with open ('color.txt', 'a') as file:
                file.write(frame.body + '\n')

if __name__ == '__main__':
    try:
        EST = sys.argv[1]
    except IndexError:
        print("Inserire estensione valida")
        sys.exit(-1)

    conn = stomp.Connection([('127.0.0.1', 61613)])
    conn.set_listener('', MyListener(conn, EST))

    conn.connect(wait=True)
    conn.subscribe(destination='/queue/color', id=1, ack="auto")

    while True:
        time.sleep(60)

    conn.disconnect()