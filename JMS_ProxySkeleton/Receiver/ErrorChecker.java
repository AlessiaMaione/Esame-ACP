package Receiver;

import java.util.Hashtable;

import javax.jms.JMSException;
import javax.jms.Queue;
import javax.jms.QueueConnection;
import javax.jms.QueueConnectionFactory;
import javax.jms.QueueReceiver;
import javax.jms.QueueSession;
import javax.jms.Session;
import javax.naming.Context;
import javax.naming.InitialContext;
import javax.naming.NamingException;

public class ErrorChecker {
    
    public static void main(String[] args) {
        if(args.length != 1){
            System.exit(-1);
        }

        String messaggioLog = args[0];

        Hashtable <String, String> prop = new Hashtable<String, String>();
        prop.put("java.naming.factory.initial" , "org.apache.activemq.jndi.ActiveMQInitialContextFactory");
        prop.put("java.naming.provider.url" , "tcp://127.0.0.1:61616");

        prop.put("queue.error", "error");

        try{
            Context context = new InitialContext(prop);
            QueueConnectionFactory factory = (QueueConnectionFactory) context.lookup("QueueConnectionFactory");
            Queue queueError = (Queue) context.lookup("error");

            QueueConnection conn = factory.createQueueConnection();
            conn.start();

            QueueSession session = conn.createQueueSession(false, Session.AUTO_ACKNOWLEDGE);
            QueueReceiver receiverError = session.createReceiver(queueError);

            ErrorListener listener = new ErrorListener(messaggioLog);
            receiverError.setMessageListener(listener);

            receiverError.close();
            session.close();
            conn.close();

        }catch(NamingException e){
            e.printStackTrace();
        }catch(JMSException e){
            e.printStackTrace();
        }
    }
}
