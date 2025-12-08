'''Booking Manager. E’ un manager delle prenotazioni che riceve le richieste da un Operator in maniera
asincrona attraverso il topic request. Ricevuta una richiesta, il Booking Manager analizza il frame
STOMP, ed estrae il tipo di richiesta, i.e., CREATE o UPDATE, ed i relativi parametri. In base al tipo di
richiesta, il Booking Manager genera una richiesta verso uno degli endpoint esposti dal DB Server.'''

import stomp, requests, time

URL = "http://localhost:5000/"


class MyListener(stomp.ConnectionListener):
    def __init__(self, conn):
        self.conn = conn

    def on_message(self, frame):
        print("[Booking Manager] - Ricevuta richietsa " + frame.body)

        richiesta = frame.body.split('-')[0]

        if richiesta == 'Create':
            response = create(frame.body)
            self.conn.send("/topic/response", str(response))
            print("[Listener] - Ricevuta richiesta di creazione")

        elif richiesta == 'Update':
            response = update(frame.body)
            self.conn.send("/topic/response", str(response))
            print("[Listener] - Ricevuta richiesta di applicazione sconto")

        else:
            print("[Listener] - Richiesta non riconosciuta")


'''- Nel caso di CREATE, la richiesta dovrà prevedere nel body i parametri ricevuti dall’Operator in
formato json, e.g., {“client”:”ILoveTravel”, “hotel”:”Vesuvio”, “operator”:”operator1”,
“nights”:3, “people”:2, “cost”: “200”}.'''
def create(mess):
    prenotazione = {
        "client" : mess.split('-')[1],
        "hotel" : mess.split('-')[2],
        "operator" : mess.split('-')[3],
        "nights" : mess.split('-')[4],
        "people" : mess.split('-')[5],
        "cost" : mess.split('-')[6]
    }

    print("[Booking Manager] - Ricevuta richiesta di prenotazione " + str(prenotazione))

    response = requests.post(URL + "/prenotazioni", json=prenotazione)

    try:
        response.raise_for_status()
    except requests.exceptions.HTTPError:
        print("[Booking Manager] - Errore " + str(response.status_code))
    
    else:
        print("[Booking Manager] - Prenotazione effettuata")

    return response.json()


'''- Nel caso di UPDATE, la richiesta dovrà prevedere nel body i parametri ricevuti dall’operator in
formato json, e.g., {“operator”:”operator1”, “nights”:3, “discount”:50}.
Inviata una richiesta al DB Server, il Booking Manager si mette in attesa della risposta, che invierà poi
all’Operator attraverso un frame STOMP sul topic response'''
def update(mess):
    sconto = {
        "operator" : mess.split('-')[1],
        "nights" : mess.split('-')[2],
        "discount" : mess.split('-')[3]
    }

    print("[Booking Manager] - Richiesta di sconto " + str(sconto))

    response = requests.post(URL + "/update", json=sconto)

    try:
        response.raise_for_status()
    except requests.exceptions.HTTPError:
        print("[Booking Mnanger] - Errore " + str(response.status_code))

    else:
        print("[Booking Manager] - Applicazione sconto avvenuta con successo")

    return response.json()

if __name__ == '__main__':
    conn = stomp.Connection([('127.0.0.1', 61613)])

    conn.set_listener('', MyListener(conn))
    conn.connect(wait=True)

    conn.subscribe(destination='/topic/request', id= 1, ack="auto")

    while True:
        time.sleep(60)

    conn.disconnect()