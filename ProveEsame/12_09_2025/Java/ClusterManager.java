/* Main del Cluster Manager: avvia il server gRPC. */

package Java;

import io.grpc.Server;
import io.grpc.ServerBuilder;
import java.io.IOException;

public class ClusterManager {
    public static void main(String[] args) {
        try {
            int port = 50051; // O args[0]
            
            // Creo il servizio (che al suo interno inizializza JMS)
            ClusterManagerImpl service = new ClusterManagerImpl();

            Server server = ServerBuilder.forPort(port)
                    .addService(service)
                    .build()
                    .start();

            System.out.println("[Cluster Manager] - Server avviato su porta " + port);
            
            server.awaitTermination();
            
        } catch (IOException | InterruptedException e) {
            e.printStackTrace();
        }
    }
}