import grpc, Sensor_pb2, Sensor_pb2_grpc
import sys, random

def gen_temp():
    for i in range(5):
        temp = random.randint(50, 100)
        print(f"[Sensor] - Invio temperatura {str(temp)}")
        yield Sensor_pb2.Temp(temperatura=temp)


if __name__ == '__main__':
    try:
        port = sys.argv[1]
    except IndexError:
        print("Inserire porto valido")
        sys.exit(-1)

    channel = grpc.insecure_channel('localhost:' + port)
    stub = Sensor_pb2_grpc.SensorStub(channel)
                
    for i in range(10):
        for response in stub.Stream_temp(gen_temp()):
            print(f"[Sensor] - Risposta {response.risposta}")
        
        media = stub.get_average(Sensor_pb2.Empty())
        print("[Sensor] Media: " + str(media.mean))