'''History Server. Implementa un server Flask che espone una REST API con l’endpoint update_history.
Tale endpoint accetta richieste di tipo POST, con payload in formato json (descritto in precedenza).
Ricevuta una richiesta, l’History Server scrive (in append) sul file history.txt una stringa che è la
concatenazione dei due campi ricevuti tramite il payload della POST, cioè operation ed serial_number,
e.g., sell-20.'''

from flask import Flask, request

app = Flask(__name__)

@app.post('/update_history')
def scrivi_file():

    try:
        mess = request.get_json()

        op = mess['operation']
        id = mess['serial_number']

        with open ('history.txt', 'a') as file:
            file.write(f'{op}-{str(id)}' + '\n')
        return 'scrittura eseguita'
    
    except Exception as e:
        print("[History Server] - Errore " +str(e))
        return "errore di scrittura"

    


if __name__ == '__main__':
    app.run(debug=True)