import random, time, sys, stomp

class MyListener(stomp.ConnectionListener):
    def on_message(self, frame):
        print(f"[Client] Ricevuta richiesta {frame.body}")

if __name__ == '__main__':
    conn = stomp.Connection([('127.0.0.1', 61613)])
    conn.set_listener('', MyListener())

    conn.connect(wait=True)
    conn.subscribe(destination='/queue/response', id=1, ack='auto')

    products = ['laptop', 'smartphone']

    for i in range(10):
        time.sleep(2)
        request = 'deposita'
        id = random.randint(1, 100)
        product = random.randint(0,1)
        if product == 0:
            product = 'laptop'
        else:
            product = 'smartphone'
        MSG = f'{request} - {str(id)} - {product}'
        conn.send('queue/request', MSG)
        print(f"[Client] - Request {MSG}")

    for i in range(5):
        time.sleep(2)
        MSG = 'preleva'
        conn.send('/queue/request', MSG)
        print(f"[Client] - Request {MSG}")

    MSG = 'svuota'
    conn.send('/queue/request', MSG)
    print(f"[Client] Request {MSG}")

    while True:
        time.sleep(60)
    conn.disconnect()