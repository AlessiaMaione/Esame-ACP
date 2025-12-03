import stomp, random, sys, time
import threading as thd

Username = ['Luigi', 'Carlo', 'Anna', 'Mario', 'Maria', 'Rita', 'Rocco']
H = ['Vesuvio', 'Giglio', 'Verde', 'Cornelio']

def Create_fun(Operator, conn):
    Client = Username[random.randint(0, 6)]
    Hotel = H[random.randint(0, 3)]
    Nigts = random.randint(1, 10)
    People = random.randint(1, 10)
    Cost = random.randint(50, 1000)

    request = f'Create - {Client} - {Hotel} - {Operator} - {Nigts} - {People} - {Cost}'

    conn.send("/topic/request", request)

def Update_fun(Operator, conn):
    Discount = random.randint(5, 100)
    Nights = random.randint(1, 10)

    request = f'Update - {Operator} - {Nights} - {Discount}'

class MyListener(stomp.ConnectionListener):
    def on_message(self, frame):
        print(f"[Operator] - Ricevuta richiesta {frame.body}")

if __name__ == '__main__':
    try:
        Operator = sys.argv[1]
    except IndexError:
        print("Inserire operatore valido")
        sys.exit(-1)

    conn = stomp.Connection([('127.0.0.1', 61613)])
    conn.set_listener('', MyListener())

    conn.connect(wait = True)

    threads = []

    for i in range (6):
        if(i<4):
            t = thd.Thread(target=Create_fun, args=(Operator, conn))
            t.start()
            threads.append(t)
        else:
            t = thd.Thread(target=Update_fun, args=(Operator, conn))
            t.start()
            threads.append(t)

    conn.subscribe(destination="/topic/reponse", id=1, ack='auto')

    while True:
        time.sleep(60)
    conn.disconnect()