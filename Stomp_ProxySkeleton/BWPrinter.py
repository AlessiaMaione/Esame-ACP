import sys, stomp, time

class MyListener(stomp.ConnectionListener):

    def __init__(self, conn, tipo):
        self.conn = conn
        self.tipo = tipo

    def on_message(self, frame):
        print(f"[BW Printer] - Ricevuto {frame.body}")

        type = frame.body.split('-')[1]

        if type in tipo:
            with open('bw.txt', 'a') as file:
                file.write(frame.body + "\n")

if __name__ == '__main__':
    try:
        tipo = sys.argv[1]
    except ValueError:
        print("Inserire tipo")
        sys.exit(-1)

    conn = stomp.Connection([('127.0.0.1', 61613)])
    conn.set_listener('', MyListener(conn, tipo))

    conn.connect(wait=True)
    conn.subscribe(destination="/queue/bw", id=1, ack='auto')

    time.sleep(60)
    conn.disconnect()