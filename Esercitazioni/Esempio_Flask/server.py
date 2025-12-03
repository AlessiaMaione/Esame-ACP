from flask import Flask, request
import uuid

''' Importo le classi necessarie da Flask, in questo caso flask è quella principale utilizzata per creare l'applicazione web.
request è un oggetto globale che flask rende disponibile all'interno delle funzioni delle route.
import uuid importa la libreria utile a generare ID univoci per ogni nota (come richiesto)'''

app = Flask(__name__) #Crea l'istanza principale dell'applicazione Flask
notes = {} #Inizializza un dizionario Python vuoto. Agirà come un database in memoria per memorizzare le note

@app.post('/note') #Decoratore di Flask che gli dice che la funzione definita subito dopo deve essere eseguita ogni volta che il server riceve una richiesta HTTP Post all'endpoint note
def add_note(): #funzione che gestirà la richiesta
    try:
        text = request.get_json()['text'] #Tenta di interpretare il doby della richiesta POST come un JSON e lo converte in un dizionario python e tenta di accedere alla chiave text all'interno del dizionario ottenuto
        tag = request.get_json()['tag']  #Tenta di interpretare il doby della richiesta POST come un JSON e lo converte in un dizionario python e tenta di accedere alla chiave tag all'interno del dizionario ottenuto
    except KeyError: #Se una delle chiavi non è presente nel JSON ricevuto si blocca
        print("[ADD] Bad Format")
        return {"result": "Bad format of the request", "id": -1}, 400
    
    print("[ADD] Received note", text, "with tag:", tag)

    id = uuid.uuid4().hex #Genera un id univoco. Viene creato un oggetto UUID che .hex converte in una stinga di 32 caratteri esadecimali

    notes[id] = request.get_json() #Aggiunge una nota al dizionario notes usando l'ID appena generato come chiave
    return {"result": "added", "id": id}

@app.get('/note/<id>') #Decoratore per una richiesta HTTP GET. La parte <id> definisce una variabile nell'URL.
def get_note(id): # Flask passa automaticamente il valore di <id> dall'URL come argomento alla funzione.
        
        print("[Get NOte] Received id: ", id)

        try: #Tenta di trovare la nota nel dizionario notes usando l'ID ricevuto
            response = notes[id] #Se l'ID esiste, assegna la nota trovata alla variabile response
        except KeyError: #Se l'ID non è una chiave valida nel dizionario notes
            print("[Get Note] Note not found")
            return {"result": "Note not found"}, 404 #Restituisce un essaggio di errore JSON e lo status Code HTTP 404 "Not Found"
        return response # Se il try ha successo, la funzione restituisce la nota trovata

@app.get("/notes") #Decoratore per una richiesta HTTP GET all'endpoint /notes.
def get_notes(): #Funzione che gestisce la richiesta
        
        print("[Get Notes] Received Request")
        result = [] #Inizializza una lista vuota che conterrà tutte le note
        for id, note in notes.items(): #Itera su tutte le coppie (chiave, valore) presenti nel dizionario nel formato richiesto dalla traccia e lo aggiunge alla lista result.
            result.append({"id" : id, "note": note})
        return result #Restituisce l'intera lista che FLask convertirà in un array JSON

@app.route("/note/<id>", methods = ['PUT']) # potrebbe essere utilizzato anche @app.put("/note/<id>") Decoratore "gerico" di Flask. methods = specifica che questa route risponde solo al metodo HTTP PUT
def update_note(id): #La funzione riceve l'id dall'URL
       
        msg = "updated" #Imposta un messaggio di default
        try:
            text = request.get_json()['text']
            tag = request.get_json()['tag']
        except KeyError:
            print("[Update] Bad Format")
            return {"result" : "Bad Format of the request", "id" : -1}, 400
        
        print("[Update] Received note: ", text, "with tag:", tag)

        try: #Controlla se la nota con L'id specificato esiste già nel dizionario
            print("[Update] Current note", notes[id])
        except KeyError: #Se la nota non esiste
            print("[Update] the note does not exist - a new one will be created")
            msg = "added" #cambia il messaggio in added, perchè l'operazione successiva creerà una nuova nota, come richiesto

        notes[id] = request.get_json() #Esegue l'aggiornamento
                                        # - Se l'ID esiste già, sovrascrive il vecchio valore con il nuovo JSON
                                        # - Se l'ID non esiste, crea una nuova coppia chiave-valore nel dizionario
        return {"result ": msg, "id": id} #Restituisce il messaggio e l'ID

@app.delete("/note/<id>") #Decoratore che una richiesta HTTP DELETE
def del_note(id): #Riceve l'id dall'URL
    
    print("[Delete] Received id: ", id)
    try: #Tenta di rimuovere la nota
        response = notes.pop(id) #Il metodo pop tenta di rimouvere la chiave id dal dizionario e ne restituisce il valore. Se la chiave non esiste solleva un'eccezione
    except KeyError:
        print("[Delete] Note not found")
        return{"result ": "Note not found"}, 404 #Se la nota non viene trovata restitisce un errore 404

    return {"result " : "deleted", "id": id} #Se pop ha  successo, restituisce il meessaggio di conferma e l'id della nota eliminata

@app.delete("/notes") #Decoratore per una richiesta HTTP DELETE
def del_notes(): #Funzione che gestisce la richiesta
    print("[Delete All] Received request")

    notes.clear() #Metodo del dizionare che rimuove tutti gli elementi del dizionario svuotandolo

    return{"result" : "No more notes"} #Restituisce il messaggio di conferma richiesto

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5001, debug=True)
    #Avvia il server web di sviluppo di Flask