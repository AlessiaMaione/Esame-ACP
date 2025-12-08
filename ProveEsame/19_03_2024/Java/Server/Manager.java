/* Manager. Componente Java che implementa la ricezione asincrona JMS sul topic request. 
Alla ricezione di ciascun MapMessage, il listener JMS estrae i due campi (type e value). Nel caso 
il campo type sia stats, Manager prepara un TextMessage nel quale inserisce il valore presente 
nel campo value, e lo invia sul topic stats. Nel caso il campo type sia buy, Manager scrive il 
contenuto del campo artist su un file (tickets.txt), e prepara un TextMessage nel quale inserisce il 
valore presente nel campo value, e lo invia sul topic tickets. */

package Java.Server;

import java.util.Hashtable;

import javax.jms.JMSException;
import javax.jms.Session;
import javax.jms.Topic;
import javax.jms.TopicConnection;
import javax.jms.TopicConnectionFactory;
import javax.jms.TopicSession;
import javax.jms.TopicSubscriber;
import javax.naming.Context;
import javax.naming.InitialContext;
import javax.naming.NamingException;

import Java.MyListener;

public class Manager {

    public static void main(String[] args) {
        Hashtable <String, String> prop = new Hashtable<String, String>();

        prop.put("java.naming.factory.initial", "org.apache.activemq.jndi.ActiveMQInitialContextFactory");
        prop.put("java.naming.provider.url", "tcp://127.0.0.1:61616");

        prop.put("topic.request","request");
        prop.put("topic.tickets", "tickets");
        prop.put("topic.stats", "stats");

        try {
            Context context = new InitialContext(prop);
            TopicConnectionFactory factory = (TopicConnectionFactory) context.lookup("TopicConnectionFactory");

            Topic TopicStats = (Topic) context.lookup("stats");
            Topic TopicTic = (Topic) context.lookup("tickets");
            Topic TopicReq = (Topic) context.lookup("request");

            TopicConnection conn = factory.createTopicConnection();
            conn.start();
            TopicSession session = conn.createTopicSession(false, Session.AUTO_ACKNOWLEDGE);

            TopicSubscriber sub = session.createSubscriber(TopicReq);

            MyListener listener = new MyListener(session, TopicStats, TopicTic);
            
            sub.setMessageListener(listener);


        } catch (NamingException e) {
            e.printStackTrace();
            // TODO: handle exception
        }catch(JMSException e){
            e.printStackTrace();
        }
    }
}