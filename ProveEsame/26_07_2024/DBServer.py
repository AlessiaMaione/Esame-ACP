'''DB Server. Implementa un server Flask che gestisce una collection MongoDB contenente i dati delle
prenotazioni, e che espone una REST API con due endpoint: '''


from flask import Flask, request
from pymongo import MongoClient
app = Flask(__name__)

def get_Database():
    client = MongoClient('127.0.0.1', 27017)
    return client['DataBase']


'''- Un endpoint per la creazione di una prenotazione che, ricevuta una richiesta, crea un document
all’interno di una collection MongoDB che contenga tutti i campi della prenotazione.'''
@app.post('/prenotazioni')
def crea_pren():
    db = get_Database()
    collection = db['Prenotazioni']

    try:
        data = request.get_json()
    except KeyError:
        print("[DB Server Create] - Errore")
        return {"result" : "failed"}, 500

    try:
        collection.insert_one(data)
    except Exception as e:
        print("[DB Server Create] - Errore inserimento nella collection " + str(e))
        return {"result" : "failed"}, 500
    
    else:
        print("[DB Server Create] - Prenotazione inserita con successo")
        return {"result" : "success"}, 200

'''- Un endpoint per l’applicazione di uno sconto ad alcune prenotazioni che, ricevuta una richiesta,
cerca nella collection MongoDB tutte le prenotazioni create dall’operatore specificato nel body
richiesta e che abbiano almeno un numero di notti maggiore o uguale al valore specificato nel
body della richiesta. Per tutte le prenotazioni trovate, il costo della prenotazione viene aggiornato
sottraendo al costo attuale il discount ricevuto nel body della richiesta (impostando a zero il
costo, se la sottrazione porta ad un risultato negativo).'''

@app.post('/update')
def update():
    db = get_Database()
    collection = db['Prenotazioni']

    try:
        operator = request.get_json()["operator"]
        nights = request.get_json()["nights"]
        discount = request.get_json()["discount"]
    except KeyError:
        print("[DB Server Update] - Errore")
        return {"result" : "failed"}, 500

    doc = collection.find({'operator' : operator, "nights" : {'$gte' : nights}})
    found = False

    for pren in doc:
        found = True
        new_cost = int(pren["cost"]) - int(discount)

        if new_cost < 0:
            new_cost = 0
        
        try:
            collection.update_one({'_id' : pren['_id']}, {'$set' : {'cost' : new_cost}})

        except Exception as e:
            print("[DB Server Update] - Errore applicazione sconto " +str(e))
            return {"result" : "failed"}, 500
    
    if found == False:
        print("[DB Server Update] - Nessuna prenotazione trovata")
    else:
        print("[DB Server Update] - Sconto Applicato con Successo")
        return {"result" : "success"}, 200


if __name__ == '__main__':
    app.run(debug=True)