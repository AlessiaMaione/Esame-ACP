from flask import Flask, request
from pymongo import MongoClient

app = Flask(__name__)

def get_database():
    client = MongoClient['127.0.0.1', 27017]
    db = client['GestioneHotel']

    return db

@app.post('/prenotazione')
def Create_pren():
    database = get_database()
    collection = database['Prenotazioni']

    content_type = request.headers["Content-type"]

    if content_type in "application/json":
        try:
            Client = request.get_json()["Client"]
            Hotel = request.get_json()["Hotel"]
            Operator = request.get_json()["Operator"]
            Nights = request.get_json()["NIghts"]
            People = request.get_json()["People"]
            Cost = request.get_json()["Cost"]
        except KeyError:
            return{"result" : "Bad Request"}, 400
        
        prenotazione = {
            "Client" : Client,
            "Hotel" : Hotel,
            "Operator" : Operator,
            "Nights" : Nights,
            "People" : People,
            "Cost" : Cost
        }

        try:
            collection.insert_one(prenotazione)
        except Exception as e:
            print("[DataBase] - Errore inserimento")
            return {"result" : "failed" + str(e)}
        else:
            print("[DataBase] - Prenotazione creata")
            return{"result" : "success"}
    else:
        return {"result" : "Bad Conent Type"}, 400

@app.put("/update")
def Update_pren():
    DataBase = get_database()
    collection = db['Prenotazioni']

    content_type = request.headers["Content-Type"]

    if content_type in "application/json":
        try:
            Operator = request.get_json()['Operator']
            Nights = request.get_json()['Nights']
            Discount = request.get_json()['Discount']

        except KeyError:
            return {"result" : "Bad Request"}, 400

        document = collection.find({'Operator' : Operator, 'Nights' : {'$gte' : Nights}})
        found = False

        for pren in document:
            found = True
            new_cost = int(pren['Cost']) - int(Discount)

            if new_cost<0:
                new_cost = 0
            
            try:
                collection.update_one({'id':pren['id']}, {'$set' : {'Cost' : new_cost}})
            except Exception as e:
                print("[DataBase] - Errore Upgrate")
                return{"result" : "failed " +str(e)}

        if found == False:
            return{"result" : "Failed - Nessuna prenotazione trovata"}

        else:
            print("[Database] - Sconto applicato")
            return{"result" : "success"}
    else:
        return{"Result" : "Bad Content type"}, 400


if __name__ == '__main__':
    app.run(debug=True)