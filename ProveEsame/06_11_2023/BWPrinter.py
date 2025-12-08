'''BW Printer. Implementa la ricezione sulla STOMP Queue bw e prevede come parametro di avvio (da 
terminale) una stringa tra bw o gs. Alla ricezione di ciascun messaggio, il listener STOMP di BW Printer 
estrae il contenuto del messaggio, verifica se esso contiene la stringa ricevuta in input e, in caso 
affermativo, scrive su file (bw.txt) e stampa a video il messaggio appena ricevuto.'''  


import stomp, sys, time

class MyListener(stomp.ConnectionListener):
    def __init__(self, conn, tipo):
        self.conn = conn
        self.tipo = tipo

    def on_message(self, frame):
        print("[BW Printer] - Ricevuto " + frame.body)

        t= frame.body.split('-')[1]

        if t == self.tipo:
            with open ('bw.txt', 'a') as file:
                file.write(frame.body + '\n')

if __name__ == '__main__':
    try:
        TIPO = sys.argv[1]
    except IndexError:
        print("Inserire tipo valido")
        sys.exit(-1)

    conn = stomp.Connection([('127.0.0.1', 61613)])
    conn.set_listener('', MyListener(conn, TIPO))

    conn.connect(wait = True)

    conn.subscribe(destination='/queue/bw', id=1, ack="auto")

    while True:
        time.sleep(60)

    conn.disconnect()