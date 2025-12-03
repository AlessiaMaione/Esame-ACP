from PrinterImpl import PrinterImpl
import sys

HOST = 'localhost'

if __name__ == '__main__':
    try:
        PORT =sys.argv[1]
    except (IndexError, ValueError):
        print("Inserie Porto valido")
        sys.exit(-1)

    skeleton = PrinterImpl(HOST, PORT)
    skeleton.run_Skeleton()