'''Operator. E’ un operatore che può effettuare richieste di creazione prenotazione ed applicazione sconto
ad alcune prenotazioni (in base all’operatore ed al numero di notti), verso il Booking Manager. L'invio
di una richiesta consiste nella creazione di un frame STOMP nel quale inserire una stringa che concateni
il tipo di richiesta ed i relativi parametri. Le richieste sono inviate sul topic request.'''

import threading as thd
import stomp, time, random, sys

clienti = ["Mario", "Rita", "Gianni", "Luigi", "Alba", "Maria", "Anna"]
alberghi = ["A", 'B', 'C', 'D', 'E', 'F', 'G']

class MyListener(stomp.ConnectionListener):
    def __init__ (self, conn):
        self.conn = conn

    def on_message(self, frame):
        print("[Operator] - Ricevuto " +frame.body)

'''- Per creare una prenotazione, l’Operator invia una richiesta di tipo CREATE con i seguenti
attributi: client (username del cliente), hotel (nome dell’hotel), operator (username
dell’operatore), nights (numero di notti), people (numero di persone), cost (costo in Euro)'''

def create(operatore, conn):
    username = clienti[random.randint(0, 6)]
    hotel = alberghi[random.randint(0, 6)]
    nights = random.randint(1, 10)
    people = random.randint(1, 10)
    cost = random.randint(50, 2000)

    request = f'Create-{username}-{hotel}-{operatore}-{nights}-{people}-{cost}'
    conn.send("/topic/request", request)
    print(f"[Operator] - Inviata richiesta di prenotazione \n {str(request)} \n")



'''- Per applicare uno sconto alle prenotazioni create da un operatore e con almeno un certo numero
di notti, l’Operator invia una richiesta di tipo UPDATE con i seguenti attributi: discount (sconto
in Euro da applicare), operator (operatore), nights (numero di notti). N.B.: operator e nights
rappresentano i criteri per l’applicabilità dello sconto.'''

def update(operatore, conn):
    discount = random.randint(10, 10000)
    nights = random.randint(1, 10)

    request = f'Update-{operatore}-{nights}-{discount}'
    conn.send('/topic/request', request)

    print(f"[Operator] - Inviata richiesta di applicazione sconto '\n' {str(request)} '\n'")


'''Le risposte a tali richieste saranno ricevute in maniera asincrona sul topic response. Una volta ricevuta
una risposta, l’Operator mostra a video il contenuto della risposta.'''


'''Operator avvia 6 thread: i primi 4 thread generano una richiesta CREATE, mentre i successivi 2
generano una richiesta UPDATE. N.B.: i valori dei campi delle richieste possono essere scelti in maniera
casuale, tranne quello operator che dovrà essere quello passato da riga di comando.'''

if __name__ == '__main__':
    try:
        OP = sys.argv[1]
    except IndexError:
        print("Inserire Operatore")

    conn = stomp.Connection([('127.0.0.1', 61613)])
    conn.set_listener('', MyListener(conn))

    conn.connect(wait=True)

    threads = []

    for i in range (6):
        time.sleep(3)
        if i<4:
            t = thd.Thread(target=create, args=(OP, conn,))
            t.start()
            threads.append(t)
        else:
            t = thd.Thread(target=update, args=(OP, conn,))
            t.start()
            threads.append(t)
    
    conn.subscribe(destination='/topic/response', id=1, ack="auto")
    
    for thread in threads:
        thread.join()

    while True:
        time.sleep(60)

    conn.disconnect()