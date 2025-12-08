/* Info Filter. Implementa la ricezione asincrona sulla JMS Queue info. Alla ricezione di ciascun messaggio,
il listener JMS di Info Filter estrae il contenuto del messaggio, se esso contiene il valore 1, allora scrive il
contenuto del messaggio sul file info.txt (oltre che visualizzarla a video). */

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

public class InfoFilter {
    public static void main(String[] args) {
        
        Hashtable <String, String> prop = new Hashtable<String, String>();

        prop.put("java.naming.factory.initial", "org.apache.activemq.jndi.ActiveMQInitialContextFactory");
        prop.put("java.naming.provider.url", "tcp://127.0.0.1:61616");

        prop.put("queue.info", "info");

        try {
            Context context = new InitialContext(prop);
            QueueConnectionFactory factory = (QueueConnectionFactory) context.lookup("QueueConnectionFactory");

            Queue InfoQ = (Queue) context.lookup("info");

            QueueConnection conn = factory.createQueueConnection();
            conn.start();
            QueueSession session = conn.createQueueSession(false, Session.AUTO_ACKNOWLEDGE);

            QueueReceiver InfoRecv = session.createReceiver(InfoQ);
            InfoListener InfoList = new InfoListener();

            InfoRecv.setMessageListener(InfoList);

            InfoRecv.close();
            session.close();
            conn.close();

        } catch (NamingException e) {
            e.printStackTrace();
            // TODO: handle exception
        }catch(JMSException e){
            e.printStackTrace();
        }
    }
    
}
