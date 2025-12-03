from PrinterProxy import PrinterProxy
import sys, random, time

path = '/user/file_'
estensioni = ['doc', 'txt']
tipi = ['color', 'bw', 'gs']

HOST = 'localhost'

if __name__ == '__main__':
    try:
        PORT = sys.argv[1]
    except IndexError:
        print("Inserire porto valido")
        sys.exit(-1)

    proxy = PrinterProxy(PORT, HOST)

    for i in range (10):
        Num = random.randint(0, 100)
        estensione = estensioni[random.randint(0, 1)]
        pathFile = f'{path}{Num}. {estensione}'
        tipo = tipi[random.randint(0, 2)]

        proxy.print(pathFile, tipo)
        time.sleep(1)