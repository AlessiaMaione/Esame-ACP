package Java;

import java.util.Hashtable;

import javax.jms.JMSException;
import javax.jms.Session;
import javax.jms.Topic;
import javax.jms.TopicConnection;
import javax.jms.TopicConnectionFactory;
import javax.jms.TopicSession;
import javax.jms.TopicSubscriber;
import javax.naming.InitialContext;
import javax.naming.NamingException;
import javax.jms.*;
import javax.naming.*;

public class Manager {
    public static void main(String[] args) {
        Hashtable <String, String> prop = new Hashtable<String, String>();

        prop.put("java.naming.factory.initial" , "org.apache.activemq.jndi.ActiveMQInitialContextFactory");
        prop.put("java.naming.provider.url" , "tcp://127.0.0.1:61616");
        prop.put("topic.request", "request");
        prop.put("topic.tickets", "tickets");
        prop.put("topic.stats", "stats");

        try {
            Context context = new InitialContext(prop);

            TopicConnectionFactory factory = (TopicConnectionFactory) context.lookup("TopicConnectionFactory");
            Topic topicreq = (Topic) context.lookup("request");
            Topic topicTickets = (Topic) context.lookup("tickets");
            Topic topicStats = (Topic) context.lookup("stats");

            TopicConnection conn = factory.createTopicConnection();
            conn.start();

            TopicSession session = conn.createTopicSession(false, Session.AUTO_ACKNOWLEDGE);

            TopicSubscriber sub = session.createSubscriber(topicreq);

            MyListener listener = new MyListener(session, topicTickets, topicStats);
            sub.setMessageListener(listener);
            
        
        } catch (NamingException e) {
            e.printStackTrace();
            // TODO: handle exception
        }catch(JMSException e){
            e.printStackTrace();
        }
    }    
}
