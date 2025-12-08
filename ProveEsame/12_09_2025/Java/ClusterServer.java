/* Main del Cluster Manager: Configura JNDI, connette JMS e avvia il server gRPC. */


import io.grpc.Server;
import io.grpc.ServerBuilder;
import java.io.IOException;
import java.util.Hashtable;
import javax.jms.*;
import javax.naming.*;

public class ClusterServer {

    public static void main(String[] args) {
        
        // Configurazione JNDI
        Hashtable<String, String> prop = new Hashtable<>();
        prop.put("java.naming.factory.initial", "org.apache.activemq.jndi.ActiveMQInitialContextFactory");
        prop.put("java.naming.provider.url", "tcp://127.0.0.1:61616");
        
        // Mapping Topic (JMS Topic per Pub/Sub)
        prop.put("topic.gpu", "gpu");
        prop.put("topic.rt", "rt");

        try {
            Context ctx = new InitialContext(prop);
            TopicConnectionFactory factory = (TopicConnectionFactory) ctx.lookup("TopicConnectionFactory");

            Topic topicGPU = (Topic) ctx.lookup("gpu");
            Topic topicRT = (Topic) ctx.lookup("rt");

            // Connessione JMS (condivisa con l'implementazione)
            TopicConnection conn = factory.createTopicConnection();
            conn.start(); // FONDAMENTALE

            // Avvio Server gRPC
            // Passo la connessione e i topic all'implementazione
            ClusterManagerImpl service = new ClusterManagerImpl(conn, topicGPU, topicRT);
            
            // Porta 50051 (o args[0])
            Server server = ServerBuilder.forPort(50051)
                    .addService(service)
                    .build()
                    .start();

            System.out.println("[Server] Cluster Manager avviato sulla porta " + server.getPort());
            
            // Blocco il main finché il server gira
            server.awaitTermination();

        } catch (NamingException | JMSException | IOException | InterruptedException e) {
            e.printStackTrace();
        }
    }
}