public package Java;


import org.apache.activemq.thread.Task;

import io.grpc.Grpc;
import io.grpc.InsecureChannelCredentials;
import io.grpc.ManagedChannel;

class Client {
    private final ServiceGrpc.ServiceBlockingStub stub;

    public Client(ManagedChannel channel){
        stub.ServiceGrpc.nerBlockingStub(channel);
    }

    public void deploy(int id, String name, String type){
        Task t = Task.newBuilder().setId(id).setName(name).setString(type);
        StringMessage response = stub.deploy(t);
        System.out.println("Ricevuto " + response.getMess());
    }

    public void stop_all(String mess){
        StrimgMessage m = StringMessage.newBuilder().setMess(mess).build();
        StringMessage response = stub.stop_all(m);

        System.out.println("Ricevuto " + response.getMess());
    }

    public static void main(String[] args) {
        String target = "localhost:" + args[0];
        ManagedChannel channel = Grpc.newChannelBuilder(target, InsecureChannelCredentials.create()).build();
        Client c = new Client(channel);
        
        ClientThread thread[] = new ClientThread[5];

        for(int i =0; i<5; i++){
            thread[i] = new ClientThread(c);
            thread[i].start();
        }

        for (int i = 0; i<5; i++){
            try {
                thread[i].join();
            } catch (InterruptedException e) {
                // TODO Auto-generated catch block
                e.printStackTrace();
            }
        }

        channel.shutdown();
    }
}