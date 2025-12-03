
import java.io.IOException;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;

import io.grpc.Grpc;
import io.grpc.InsecureServerCredentials;
import io.grpc.Server;

public class ClusterManager {
    public Server server;

    public void server(){
        ExecutorService executor = Executors.newFixedThreadPool(10);

        try{
            server = Grpc.newServerBuilderForPort(0, InsecureServerCredentials.create())
            .executor(executor)
            .addService(new ClusterImpl())
            .build()
            .start();

            System.out.println("port " + server.getPort());
            server.awaitTermination();
        }catch(IOException e){
            e.printStackTrace();
        }catch(InterruptedException e){
            e.printStackTrace();
        }
    }

    public static void main(String[] args) {
        ClusterManager clusterManager = new ClusterManager();
        clusterManager.server();
    }
    
}
