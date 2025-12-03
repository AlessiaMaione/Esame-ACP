from flask import Flask, request

app = Flask(__name__)

@app.post('/update_history')
def scrittura_file():
    richiesta = request.get_json()

    op = richiesta['Operazione']
    id = richiesta['Serial Number']

    with open('history.txt', 'a') as file:
        file.write(f"{str(op)}-{str(id)}" + "\n")

    return 'Scrittura eseguita'

if __name__ == '__main__':
    app.run(debug=True)