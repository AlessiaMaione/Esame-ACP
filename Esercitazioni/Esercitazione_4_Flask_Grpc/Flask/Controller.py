from flask import Flask, request
from pymongo import MongoClient

app = Flask(__name__)

#Get database
def get_database():
    client = MongoClient("127.0.0.1", 27017)

    return client['sensor_data']


@app.post('/sensor')
def add_sensor():
    body = request.get_json()

    db = get_database()

    sensor_collection = db['sensors']

    result = None
# Effettuo l'inserimento del document nella collection
    try:
        result = sensor_collection.insert_one(body)
    except Exception as e:
        print("[Add Sensor] Operazione fallita")
        return{"result" : "failed - " +str(e)}, 500
    else:
        print("[Add Sensor] Aggiungo nuovo sensore")
        return{'result' : 'success'}

@app.post('/data/<data_type>')
def store_data(data_type):
    body = request.get_json()
    db = get_database()

    if data_type == 'temp':
        data_collection = db['data_temp']
    elif data_type == 'press':
        data_collection = db['data_press']
    else:
        return{'result' : 'Tipo non supportato'}, 400

    try:
        data_collection.insert_one(body)
    except Exception as e:
        print("[Store data] Operazione fallita")
        return{'result' : 'failed - ' +str(e)}, 500
    else:
        print("[Store data]", data_type, "  Salvato nel databse")
        return{'result' : 'success'}

if __name__ == '__main__':
    app.run(debug=True, port=5001)