''' Checker. E' un'applicazione Python. Implementa la ricezione sulle code STOMP low, mid, e high.
    Calcola Min, Max e Moda delle misurazioni ricevute.
    Se riceve su HIGH, scrive anche su file alerts.txt.
'''

import stomp, time, sys
import threading as thd

# Stato Condiviso
misurazioni = []
lock = thd.Lock()

def stats(valore, queue):
    with lock: # Protezione Thread-Safe
        misurazioni.append(valore)
        
        # Se lista vuota (impossibile qui, ma per sicurezza)
        if not misurazioni:
            return

        # 1. Min e Max (facili)
        val_min = min(misurazioni)
        val_max = max(misurazioni)

        # 2. Calcolo MODA Manuale (Il tuo stile)
        frequenze = {}
        for m in misurazioni:
            if m in frequenze:
                frequenze[m] += 1
            else:
                frequenze[m] = 1
        
        media = None
        max_occ = -1
        
        for val, occ in frequenze.items():
            if occ > max_occ:
                max_occ = occ
                media = val
        
        # Stampa a video
        print(f"[{queue.upper()}] Ricevuto: {valore}")
        print(f"   -> STATS: Min={val_min}, Max={val_max}, Media={media}")



class LowListener(stomp.ConnectionListener):
    def on_message(self, frame):
        if frame.headers['destination'] == '/queue/low':
            try:
                # Parsing stringa "21.5-LOW"
                valore = float(frame.body.split('-')[0])
                stats(valore, "low")
            except Exception as e:
                print(f"[Low] Errore: {e}")

class MidListener(stomp.ConnectionListener):
    def on_message(self, frame):
        if frame.headers['destination'] == '/queue/mid':
            try:
                valore = float(frame.body.split('-')[0])
                stats(valore, "mid")
            except Exception as e:
                print(f"[Mid] Errore: {e}")

class HighListener(stomp.ConnectionListener):
    def on_message(self, frame):
        if frame.headers['destination'] == '/queue/high':
            try:
                valore = float(frame.body.split('-')[0])
                stats(valore, "high")
                
                # Scrittura su file (Solo per HIGH)
                with open("alerts.txt", "a") as f:
                    f.write(f"ALERT HIGH: {frame.body}\n")
                
            except Exception as e:
                print(f"[High] Errore: {e}")


if __name__ == '__main__':
    # Connessione
    conn = stomp.Connection([('127.0.0.1', 61613)])

    # Registro i Listener
    conn.set_listener('Low', LowListener())
    conn.set_listener('Mid', MidListener())
    conn.set_listener('High', HighListener())

    conn.connect(wait=True)

    # Sottoscrizioni
    conn.subscribe(destination='/queue/low', id=1, ack='auto')
    conn.subscribe(destination='/queue/mid', id=2, ack='auto')
    conn.subscribe(destination='/queue/high', id=3, ack='auto')

    # Loop infinito
    while True:
        time.sleep(60)
    conn.disconnect()