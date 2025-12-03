import requests, random
''' Importa la libreria requests, che è lo standard de-facto in Python per effettuare chiamate HTTP (POST, GET, PUT, DELETE).
Importa la libreria random, usata per generare dati casuali (numeri e scelte)'''

notes = {} #Inizializza un dizionario locale
tags = ['work', 'sport'] #lista di tag usati dalla funzione generate_note
server_address = 'http://127.0.0.1:5001' #Definisce l'indirizzo base dle server. Deve corrispondere esattamente a host e port definiti in server.py

#Generate a random note
def generate_note(): #Restituisce note con dati casuali
    text = "note - " + str(random.randint(0, 100))
    tag = tags[random.randint(0,1)]

    note = {'text' : text, "tag" : tag}

    return note

#Select an existing note a return the ID
def select_random_note(): #Seleziona un ID a caso dal dizionario locale notes
    keys = list(notes.keys()) #Converte le chiavi (gli ID) del dizionario notes in una lista
    keys_len = len(keys)

    random_existing_id = keys[random.randint(0, keys_len-1)] #Seleziona un indice casuale valido per la lista e restituisce l'ID a quell'indice

    return random_existing_id

def add_note(note):

    #Build resource endopoint
    resourse_location = server_address + '/note' #Costruisce l'URL completo per la richiesta

    #Make a POST request containing the note as json payload
    resp = requests.post(resourse_location, json=note)  #Esegue la chiamata HTTP POST
    # resource è l'url da contattare, json la libreria converte automaticamente il dizionario note in una stringa json

    #Check for response error
    try:
        resp.raise_for_status() ### la chiamata solleva un HTTPError se lo status code è diverso da 200
        #Controlla lo status cod edella risposta. Se lo status è un errore, solleva un'eccessione HTTPError. Se lo status è 2xx, non fa nulla
    except requests.exceptions.HTTPError: #Se ha sollevato un'eccezione, stampa l'errore e restituisce -1 per segnalare il fallimento
        print("Received an error:" + str(resp.status_code))
        print(resp.json())
        return -1
    else: #viene eseguito solo se il try non ha sollevato eccezioni
        #Get the JSON response
        resp_json = resp.json() #converte la risposta JSON del server in un dizionario

        #Store the nwe versione locally
        notes[resp_json['id']] = note #Salva l anota nel dizionario locale, usando l'ID restiuito dal server
        return resp_json['id'] #Restituisce l'ID della nuova nota
        
def get_note(id):

    # Build resource endpoint
    resourse_location = server_address + '/note/' + str(id) #costruisce l'url inlcudendo l'id
    resp = requests.get(resourse_location) #esegue la chiamata HTTP GET

    # Check for response error
    try:
        resp.raise_for_status() ### la chiamata solleva un HTTPError se lo status code è diverso da 200

    except requests.exceptions.HTTPError:
        print("Received an error: " + str(resp.status_code))
        print(resp.json())
        return -1

    else:

        # Get the JSON response
        resp_json = resp.json()

        # Update the local version
        notes[id] = resp_json #Aggiorna la versione locale della nota con quella scaricata dal server

        return resp.json() #restituisce la nota recuperata

def get_notes():

    # Build resource endpoint
    resourse_location = server_address + '/notes' #Costruisce l'URL
    resp = requests.get(resourse_location) #Esegue la chiamata HTTP GET  a /notes

    # Check for response error
    try:
        resp.raise_for_status() ### la chiamata solleva un HTTPError se lo status code è diverso da 200

    except requests.exceptions.HTTPError:
        print("Received an error: " + str(resp.status_code))
        print(resp.json())
        return -1

    else:
        # Get the JSON response
        resp_json = resp.json() #ottiene la lista di note dal server

        # Store the new version locally
        for note in resp_json: #itera sulla lista ricevuta
            notes[note['id']] = note['note'] #Aggiorna il dizionario locale. Prende l'id da note['id'] e la nota da note['note']

        return resp_json



def update_note(id, note):

    #Build resource endopoint
    resource_location = server_address + '/note/' + str(id)

    #make an UPDATE request containing the note as json payload
    resp = requests.put(resource_location, json=note) #Esegue la hciamate HTTP PUT, inviando la nuova versine della nota nel body JSON

    #check for response error
    try:
        resp.raise_for_status()
    except requests.exceptions.HTTPError:
        print("Received an error" + str(resp.status_code))
        print(resp.json())
        return -1

    else:
        #get the JSON response
        resp_json = resp.json()

        #Store a local versione
        notes[resp_json['id']] = note #Aggiorna la versione locale con la nuova nota inviata

        return resp_json['id']

def del_note(id):

    # Build resource endpoint
    resourse_location = server_address + '/note/' + str(id)
    resp = requests.delete(resourse_location) #Esegue la chiamate HTTP DELETE sull'URL della nota specificata

    # Check for response error
    try:
        resp.raise_for_status() ### la chiamata solleva un HTTPError se lo status code è diverso da 200

    except requests.exceptions.HTTPError:
        print("Received an error: " + str(resp.status_code))
        print(resp.json())
        return -1

    else:

        # Get the JSON response
        resp_json = resp.json()

        # Update the local version
        notes.pop(id) #Se la chiamate al server ha successo, rimuove la nota anche dal dizionario locale notes

        return resp.json()['id']

def del_notes():

    # Build resource endpoint
    resourse_location = server_address + '/notes'
    resp = requests.delete(resourse_location) #Esegue la chiamata HTTP DELETE a /notes

    # Check for response error
    try:
        resp.raise_for_status() ### la chiamata solleva un HTTPError se lo status code è diverso da 200

    except requests.exceptions.HTTPError:
        print("Received an error: " + str(resp.status_code))
        return -1

    else:

        # Get the JSON response
        resp_json = resp.json()

        # Update the local version
        notes.clear() #Se  la chiamata ha succcesso, svuota anche il dizionario locale

        return 0 #ritorna 0


if __name__ == '__main__':
    #add new notes
     for i in range (2):
        note = generate_note()
        id_note = add_note(note)
        ''' Viene eseguito il ciclo due volte e ad ogni ciclo genera una nota e la invia al server
            tramite add_note'''

        if id_note == -1:
            print("[Main] No not4e Added")
        else:
            print("[Main] New note added with id: ", id_note)
            print("[Main] note: ", str(notes[id_note]))

        #Retreive a note
        id_note = select_random_note() #seleziona uno degli id appena creati e chiede al server quella specifica nota tramite get_note
        note = get_note(id_note)

        if id_note == -1:
            print("[Main] Retrieve failed")
        else:
            print("[main] Retritive note:", str(note))
        
        # Retreieve all notes
        updated_notes = get_notes() #Chiede al server l'elenco completo di tutte le note
        if updated_notes == -1:
            print("[MAIN] Retrieve failed")
        else:
            print("[MAIN] Retrieved the following notes")

        for note in updated_notes:
            print(note)

        # Update a note
        note = generate_note() #genera una nuova nota e la usa per aggiornare una nota esitente scelta a caso
        id_note = select_random_note()
        id_note = update_note(id_note, note)
    
        if id_note == -1:
            print("[MAIN] No note updated")
        else:
            print("[MAIN] Update the note with id:", id_note)
            print("[MAIN] Note:", str(notes[id_note]))


        # Delete a note
        id_note = select_random_note() #Seleziona una nota a caso e la elimina
        id_note = del_note(id_note)

        if id_note == -1:
            print("[MAIN] No note deleted")
        else:
            print("[MAIN] Deleted the note with id:", id_note)

      # Delete all notes
        result = del_notes() #Elimina tutte le note rimanenti sul server

        if id_note == -1:
            print("[MAIN] No notes deleted")
        else:
            print("[MAIN] Deleted all notes")