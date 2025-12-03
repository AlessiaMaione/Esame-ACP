package Server;

import java.util.Hashtable;

import javax.jms.Queue;
import javax.jms.JMSException;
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
    public void log(String messaggioLog, int tipo){
        Hashtable<String, String> prop = new Hashtable<String, String>();
        prop.put( "java.naming.factory.initial", "org.apache.activemq.jndi.ActiveMQInitialContextFactory");
        prop.put("java.naming.provider.url", "tcp://127.0.0.1:61616");

        prop.put("queue.error", "error");
        prop.put("queue.info", "info");

        try {
            Context context = new InitialContext(prop);
            QueueConnectionFactory factory = (QueueConnectionFactory) context.lookup("QueueConnectionFactory");
            Queue error = (Queue) context.lookup("error");
            Queue info = (Queue) context.lookup("error");

            QueueConnection conn = factory.createQueueConnection();

            WorkerThread t = new WorkerThread(conn, error, info, messaggioLog, tipo);
            t.start();
            
        }catch (NamingException e){
            e.printStackTrace();
        } 
        catch (JMSException e) {
            e.printStackTrace();
        }
        
    }
}
