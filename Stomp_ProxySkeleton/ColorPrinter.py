import sys, stomp, time

class MyListener(stomp.ConnectionListener):
    def __init__(self, conn, estensione):
        self.conn = conn
        self.estensione = estensione

    def on_message(self, frame):
        print(f"[Color Print] - Ricevuto {frame,body}")
        
        pathFile = frame.body.split('-')[0]
        est = pathFile.split('-')[1]

        if est in estensione:
            with open('color.txt', 'a') as file:
                file.write(frame.body + '\n')

if __name__ == '__main__':
    try:
        estensione = sys.argv[1]
    except IndexError:
        print("Inserire estensione")
        sys.exit(-1)

    conn = stomp.Connection([('127.0.0.1', 61613)])
    conn.set_listener('', MyListener(conn, estensione))

    conn.connect(wait = True)
    conn.subscribe(destination='/queue/color', id=1, ack='auto')

    time.sleep(60)
    conn.disconnect()