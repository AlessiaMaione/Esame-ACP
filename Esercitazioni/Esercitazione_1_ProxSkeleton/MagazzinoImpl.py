from MagazzinoSkeleton import MagazzinoSkeleton
from threading import Lock, Condition

class MagazzinoImpl(MagazzinoSkeleton):
    def __init__(self, ip, port, queue_size=5):
        super().__init__(ip, port)

        self.laptop_queue = []
        self.smartphone_queue = []
        self.queue_size = queue_size

        cv_laptop_lock = Lock()
        self.cv_laptop_producer = Condition(lock=cv_laptop_lock)
        self.cv_laptop_consumer = Condition(lock=cv_laptop_lock)

        cv_smartphone_lock = Lock()
        self.cv_smartphone_prod = Condition(lock=cv_smartphone_lock)
        self.cv_smartphone_cons = Condition(lock=cv_smartphone_lock)

        self.laptop_file_name = 'laptop.txt'
        self.smartphone_file_name = 'smartphone.txt'

    def deposita(self, articolo, id):

        if articolo == 'laptop':
            with self.cv_laptop_producer.acquire():
                while len(self.laptop_queue) == queue_size:
                    self.cv_laptop_producer.wait()
                    print("Coda piena. Produttore in attesa....")
                
                self.laptop_queue.append(id)
                print(f"[Produttore] - Depositato {id} in {self.laptop_queue}")
                self.cv_laptop_consumer.notify()
        
        elif articolo == 'smartphone':
            with self.cv_smartphone_prod.acquire():
                while len(self.smartphone_queue)== queue_size:
                    self.cv_smartphone_prod.wait()
                    print("Coda piena. Produttore in attesa...")
                
                self.smartphone_queue.append(id)
                print(f"[Produttore] - Depositato {id} in {self.smartphone_queue}")
                self.cv_smartphone_cons.notify()
        else:
            print("Articolo non valido")


    def preleva(self, articolo):
        if articolo == 'laptop':
            with self.cv_laptop_consumer.acquire():
                while len(self.laptop_queue) == 0:
                    self.cv_laptop_consumer.wait()
                    print("Coda vuota. Consumatore in attesa....")

                id = self.laptop_queue.pop(0)
                print(f"[Consumatore] - Prelevato {id} da {self.laptop_queue}")

                with open(self.laptop_file_name, 'a') as file:
                    file.write(str(id) + '\n')

                self.cv_laptop_producer.notify()

        elif articolo == 'smartphone':
            with self.cv_smartphone_cons.acquire():
                while len(self.smartphone_queue) == 0:
                    self.cv_smartphone_cons.wait()
                    print("Coda vuota. Consumatore in attesa....")
                
                id = self.smartphone_queue.pop(0)
                print(f"[Consumatore] - Prelevato {id} da {self.smartphone_queue}")

                with open(self.smartphone_file_name, 'a') as file:
                    file.write(str(id) + '\n')

            self.cv_smartphone_prod.notify()
        
        else:
            print("Articolo non valido")
        