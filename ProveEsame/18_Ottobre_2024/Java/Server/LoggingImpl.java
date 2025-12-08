/*Logging Server. Fornisce l’interfaccia ILogging e il relativo metodo void log( String, int ).
Il metodo log avvia un thread, il quale inserisce sia la stringa che il campo intero in un MapMessage JMS.
Il messaggio viene scritto nella JMS Queue error se il messaggio contiene il tipo pari a 2, nella JMS
Queue info negli altri casi. Il metodo void log( String, int ) deve essere eseguito un mutua esclusione. */

package Java.Server;

import java.util.Hashtable;

import javax.jms.JMSException;
import javax.jms.Queue;
import javax.jms.QueueConnection;
import javax.jms.QueueConnectionFactory;
import javax.naming.Context;
import javax.naming.InitialContext;
import javax.naming.NamingException;

public class LoggingImpl extends LoggingSkeleton{

    public LoggingImpl(int port){
        super(port);
    }

    @Override
    public void log(String messaggioLog, int  tipo){

        Hashtable <String, String> prop = new Hashtable<String, String>();

        prop.put("java.naming.factory.initial", "org.apache.activemq.jndi.ActiveMQInitialContextFactory");
        prop.put("java.naming.provider.url", "tcp://127.0.0.1:61616");

        prop.put("queue.error", "error");
        prop.put("queue.info", "info");

        try {
            Context context = new InitialContext(prop);

            QueueConnectionFactory factory = (QueueConnectionFactory) context.lookup("QueueConnectionFactory");

            Queue ErrorQ = (Queue) context.lookup("error");
            Queue InfoQ = (Queue) context.lookup("info");

            QueueConnection conn = factory.createQueueConnection();

            LoggingThread thd = new LoggingThread(conn, ErrorQ, InfoQ, messaggioLog, tipo);
            thd.start();
            
            
        } catch (NamingException e) {
            // TODO: handle exception
            e.printStackTrace();
        }catch (JMSException e){
            e.printStackTrace();
        }

    }
    
}
