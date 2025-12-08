'''Sensor è un sensore che funge da client gRPC verso il componente Checker. Il sensore può effettuare l 'invio di uno
stream di dati di temperatura e la richiesta della media delle temperature collezionate da Checker. L'invio dello stream di
temperature è effetuato invocando il metodo string stream_temp(int) offerto da checker. I valori di temperatura
da inviare sono 5 per ogni richiesta, generati in maniera casuale, scegliendo nel range [50, 100]. Per tale metodo
è necessario considerare una iterazione tra server e checker di tipo gRPC streaming client.
La richiesta della media delle temperature è effettuata invocando il metodo float get_average(), offerto da Checker.
Per tale metodo l'interazione tra Sensor e Checker è di tipo unary.
Sensor in totale effettua 10 invocazioni, 5 di stream_temp e 5 di get_average, alternando le invocazioni, e stampa a video
i risultati ottenuti dal Checker'''

import grpc, Checker_pb2, Checker_pb2_grpc
import random, sys, time

def genera_temp():
    for i in range(5):
        time.sleep(2)
        temperatura = random.randint(50, 100)
        mess = Checker_pb2.Temperatura(temperatura=temperatura)
        print("[Sensor] - Rilevata Temperatura " + str(temperatura))

        yield mess


if __name__ == '__main__':
    try:
        PORT = sys.argv[1]
    except IndexError:
        print("Inserire un porto valido")
        sys.exit(-1)

    channel = grpc.insecure_channel('localhost:' + str(PORT))
    stub = Checker_pb2_grpc.CheckerStub(channel)

    for i in range (10):
        if (i%2 == 0):
            response = stub.Stream_Temp(genera_temp())
            print(f"[Sensor] - Generate temperature: \n {response.message}")


        else:
            media = stub.get_Average(Checker_pb2.Empty())
            print(f"[Sensor] - La media è {str(media.media)}")

    channel.close()