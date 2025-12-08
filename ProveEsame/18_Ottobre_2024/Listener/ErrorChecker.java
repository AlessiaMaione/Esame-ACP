/*Error Checker. Implementa la ricezione asincrona sulla JMS Queue error e prevede come parametro di avvio (da terminale)
una stringa tra fatal o exception. Alla ricezione di ciascun messaggio, il listener JMS di Error Checker estrae il
contenuto del messaggio, verifica se esso contiene la stringa ricevuta in input e, in caso affermativo,
scrive su file (error.txt) e stampa a video il messaggio appena ricevuto */

package Listener;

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
            System.out.println("Inserire fatal o exception");
            System.exit(-1);
        }

        String messaggioLog = args[0];

        Hashtable <String, String> prop = new Hashtable<String, String>();
        
        prop.put("java.naming.factory.initial", "org.apache.activemq.jndi.ActiveMQInitialContextFactory");
        prop.put("java.naming.provider.url", "tcp://127.0.0.1:61616");

        prop.put("queue.error", "error");

        try {
            Context context = new InitialContext(prop);

            QueueConnectionFactory factory = (QueueConnectionFactory) context.lookup("QueueConnectionFactory");
            Queue ErrorQ = (Queue) context.lookup("error");

            QueueConnection conn = factory.createQueueConnection();
            conn.start();
            QueueSession session = conn.createQueueSession(false, Session.AUTO_ACKNOWLEDGE);

            QueueReceiver ErrorRecv = session.createReceiver(ErrorQ);

            ErrorListener ErrListener = new ErrorListener(messaggioLog);
            ErrorRecv.setMessageListener(ErrListener);

            ErrorRecv.close();
            session.close();
            conn.close();

            
        } catch (NamingException e) {
            // TODO: handle exception
            e.printStackTrace();
        }catch(JMSException e){
            e.printStackTrace();
        }
    }
    
}
