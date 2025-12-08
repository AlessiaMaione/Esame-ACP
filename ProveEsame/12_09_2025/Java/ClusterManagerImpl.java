/* Cluster Manager. E' un server Java gRPC e client JMS, che riceve le richieste da Client. Per ogni
invocazione di deploy o stop_all il manager avvia un thread che verifica il campo type ed invia un
TextMessage sul topic gpu se il tipo è gpu-bound o su quello rt se invece il tipo è real-time. */

package Java;

import io.grpc.stub.StreamObserver;
import java.util.Hashtable;
import javax.jms.*;
import javax.naming.*;

public class ClusterManagerImpl extends ServiceGrpc.ServiceImplBase {
    
    private TopicConnection conn;
    private Topic topicGPU;
    private Topic topicRT;

    public ClusterManagerImpl() {
        Hashtable<String, String> prop = new Hashtable<String, String>();
        prop.put("java.naming.factory.initial", "org.apache.activemq.jndi.ActiveMQInitialContextFactory");
        prop.put("java.naming.provider.url", "tcp://127.0.0.1:61616");
        
        prop.put("topic.gpu", "gpu");
        prop.put("topic.rt", "rt");

        try {
            Context context = new InitialContext(prop);
            TopicConnectionFactory factory = (TopicConnectionFactory) context.lookup("TopicConnectionFactory");

            // Salvo nelle variabili di istanza
            this.topicGPU = (Topic) context.lookup("gpu");
            this.topicRT = (Topic) context.lookup("rt");

            this.conn = factory.createTopicConnection();
            this.conn.start(); // Fondamentale

        } catch (Exception e) {
            e.printStackTrace();
        }
    }

    @Override
    public void deploy(Task request, StreamObserver<Empty> responseObserver) {
        int id = request.getId();
        String name = request.getName();
        String type = request.getType();

        // Messaggio: operazione-id-name
        String mess = "deploy-" + id + "-" + name;
        System.out.println("[Cluster Impl] - Messaggio ricevuto " + mess);
        
        // Passo la connessione e i topic al thread
        ClusterThread t = new ClusterThread(conn, topicGPU, topicRT, mess, type);
        t.start();

        // Rispondo Empty
        responseObserver.onNext(Empty.newBuilder().build());
        responseObserver.onCompleted();
    }

    @Override
    public void stop_all(StopRequest request, StreamObserver<Empty> responseObserver) {
        String type = request.getType();
        String mess = "stop_all";
        
        System.out.println("[Cluster Impl] - Messaggio ricevuto " + mess);
        
        ClusterThread t = new ClusterThread(conn, topicGPU, topicRT, mess, type);
        t.start();

        responseObserver.onNext(Empty.newBuilder().build());
        responseObserver.onCompleted();
    }
}