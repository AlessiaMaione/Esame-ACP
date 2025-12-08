'''User. E’ un client utilizzato per la richiesta di job di stampa al Printer Server. L'invio di una richiesta
consiste nella invocazione del metodo void print(String, int) specificato nell'interfaccia IPrinter. La
richiesta è caratterizzata da 1) pathFile (String), ossia il path del file da stampare, 2) tipo (String), ossia
se la stampa deve essere in bianco/nero (bw), scala di grigi (gs) o a colori (color). Il Client genera 10
richieste di stampa, invocando il metodo print per ogni richiesta (attendendo 1 secondo tra le
invocazioni). Per ciascuna richiesta, tipo è generato in maniera casuale scegliendo tra bw, gs e color,
mentre pathFile è generato in maniera casuale, come /user/file_{NUM}.{estensione}, dove {NUM} è un
valore numerico scelto casualmente tra 0 e 100, ed estensione è una stringa scelta a caso tra doc e txt.'''

from PrinterProxy import PrinterProxy
import random, sys, time

path = '/user/file_'
estensioni = ['txt', 'doc']
tipi = ['gs', 'bw', 'color']

HOST = 'localhost'

if __name__ == '__main__':
    try:
        PORT = sys.argv[1]
    except IndexError:
        print("Inserire porto valido")
        sys.exit(-1)

    proxy = PrinterProxy(HOST, PORT)

    for i in range(10):
        time.sleep(1)
        NUM = random.randint(1, 100)
        estensione = estensioni[random.randint(0,1)]
        tipo = tipi[random.randint(0,2)]
        
        pathFile = path + str(NUM) + '.' + estensione
        proxy.print(pathFile, tipo)