import stomp, random, time

class MyListener(stomp.ConnectionListener):
    def on_message(self, frame):
        print(f"[Client] Ricevuto {frame.body}")


if __name__ == '__main__':
    conn = stomp.Connection([('127.0.0.1', 61613)])
    conn.set_listener('', MyListener())

    conn.connect(wait = True)

    conn.subscribe('/queue/request', id = 1, ack= 'auto')

    for i in range (10):
        tipo = random.randint(0,1)

        if tipo == 0:
            MSG = 'preleva'
        else:
            richiesta = 'deposita'
            id = random.randint(1, 100)
            MSG = f"deposita {id}"

        conn.send('/queue/request', MSG)
        print(f"[Client] - Richiesta: {MSG}")
   
    while True:
        time.sleep(60)

    conn.disconnect()