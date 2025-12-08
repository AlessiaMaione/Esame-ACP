/* Main del Server: Configura JNDI, avvia il Consumatore JMS e lo Skeleton UDP */

package Java.Server;

import java.util.Hashtable;
import javax.jms.*;
import javax.naming.*;
import Java.Coda.*;
import Java.Interface.ITemperature;

public class TemperatureServer {

    public static void main(String[] args) {
        if (args.length != 1) {
            System.out.println("Inserire porto valido");
            return;
        }

        // Configurazione JNDI
        Hashtable<String, String> prop = new Hashtable<>();
        prop.put("java.naming.factory.initial", "org.apache.activemq.jndi.ActiveMQInitialContextFactory");
        prop.put("java.naming.provider.url", "tcp://127.0.0.1:61616");
        
        // Mappatura Code (La traccia parla di "STOMP Queue", quindi JMS Queue)
        prop.put("queue.low", "low");
        prop.put("queue.mid", "mid");
        prop.put("queue.high", "high");

        try {
            Context context = new InitialContext(prop);
            QueueConnectionFactory factory = (QueueConnectionFactory) context.lookup("QueueConnectionFactory");

            Queue qLow = (Queue) context.lookup("low");
            Queue qMid = (Queue) context.lookup("mid");
            Queue qHigh = (Queue) context.lookup("high");

            QueueConnection conn = factory.createQueueConnection();
            conn.start(); // FONDAMENTALE
            
            // Sessione unica passata al thread
            QueueSession session = conn.createQueueSession(false, Session.AUTO_ACKNOWLEDGE);

            // Creazione Coda Circolare Thread-Safe
            Coda coda = new CodaWrapper(new CodaCircolare(5));

            // Avvio Thread Consumatore JMS (separato come richiesto)
            ThreadJMS jmsThread = new ThreadJMS(coda, session, qLow, qMid, qHigh);
            jmsThread.start();

            // Creazione Implementazione (Produttore nella Coda)
            ITemperature service = new TemperatureImpl(coda);

            // Avvio Skeleton UDP
            TemperatureSkeleton skeleton = new TemperatureSkeleton(service, Integer.parseInt(args[0]));
            
            System.out.println("[Server] Avviato.");
            skeleton.run_Skeleton(); // Bloccante

        } catch (Exception e) {
            e.printStackTrace();
        }
    }
}