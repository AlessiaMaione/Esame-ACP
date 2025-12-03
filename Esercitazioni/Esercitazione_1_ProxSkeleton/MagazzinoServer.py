from MagazzinoImpl import MagazzinoImpl

if __name__ == '__main__':
    HOST = 'localhost'
    PORT = 0

    QUEUE_SIZE = 5

    magazzino = MagazzinoImpl(HOST, PORT, QUEUE_SIZE)
    magazzino.runSkeleton()

    print("Magazzino Server STARTED")