import stomp, time, requests

URL = "http://localhost:5000"


def Create(mess):
    prenotazione = {
        "Client " : mess.split('-')[1],
        "Hotel" : mess.split('-')[2],
        "Operator" : mess.split('-')[3],
        "Nights" : mess.split('-')[4],
        "People" : mess.split('-')[5],
        "Cost" : mess.split('-')[6]
    }

    response = requests.post(URL + "/prenotazione", json=prenotazione)

    try:
        response.raise_for_status()
    except requests.exceptions.HTTPError:
        print(f"[Booking Manager] - Errore Create {str(response.status_code())}")
    else:
        print(f"[Booking Manager] - Prenotazione effettuata con successo")

    return response.json()

def Update(mess):
    richiesta = {
        "Operators" : mess.split('-')[1],
        "Nights" : mess.split('-')[2],
        "Discount" : mess.split('-')[3]
    }

    response = requests.put(URL + "/update", json=richiesta)

    try:
        response.raise_for_status()
    except requests.exceptions.HTTPError:
        print(f"[Booking Manager] - Errore Update {str(response.status_code())}")

    return response.json()


class MyListener(stomp.ConnectionListener):
    def __init__(self, conn):
        self.conn = conn

    def on_message(self, frame):
        print(f"[Booking Manager] Ricevuto {frame.body}")
        richiesta = frame.body.split('-')[0]

        if richiesta in "Create":
            print("[Booking Manager] - Richiesta di prenotazione")
            response = Create(frame.body)
            conn.send("/topic/response", str(response))

        elif richiesta in "Update":
            print("[Booking Manager] - Richiesta Applicazione sconto")
            response = Update(frame.body)
            conn.send("/topic/response", str(response))



if __name__ == '__main__':
    conn = stomp.Connection([('127.0.0.1', 61613)])

    conn.set_listener('', MyListener(conn))
    conn.connect(wait=True)

    conn.subscribe(destination="/topic/request", id=1, ack='auto')

    while True:
        time.sleep(60)
    conn.disconnect()
