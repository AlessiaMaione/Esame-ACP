/* Client. Componente Java multithread che funge da client gRPC verso il Cluster Manager. */

package Java;

import io.grpc.ManagedChannel;
import io.grpc.ManagedChannelBuilder;
import io.grpc.InsecureChannelCredentials; // Se usi versioni nuove, altrimenti ManagedChannelBuilder

public class Client {
    // Uso lo stub bloccante del servizio definito nel proto 'Service'
    private final ServiceGrpc.ServiceBlockingStub stub;

    public Client(ManagedChannel channel) {
        stub = ServiceGrpc.newBlockingStub(channel);
    }

    public void deploy(int id, String name, String type) {
        Task t = Task.newBuilder().setId(id).setName(name).setType(type).build();
        stub.deploy(t); // Ritorna Empty
        System.out.println("[Client] - Deploy inviato");
    }

    public void stop_all(String type) {
        StopRequest req = StopRequest.newBuilder().setType(type).build();
        stub.stop_all(req);
        System.out.println("[Client] - Stop All inviato");
    }

    public static void main(String[] args) {
        String target = "localhost:50051"; // O da args
        
        ManagedChannel channel = ManagedChannelBuilder.forTarget(target)
                .usePlaintext()
                .build();
        
        Client c = new Client(channel);

        ClientThread[] threads = new ClientThread[5];

        for (int i = 0; i < 5; i++) {
            threads[i] = new ClientThread(c);
            threads[i].start();
        }

        for (int i = 0; i < 5; i++) {
            try {
                threads[i].join();
            } catch (InterruptedException e) {
                e.printStackTrace();
            }
        }

        channel.shutdown();
    }
}