package Java;

import java.util.Hashtable;
import java.util.Random;

import javax.jms.JMSException;
import javax.jms.MapMessage;
import javax.jms.Session;
import javax.jms.Topic;
import javax.jms.TopicConnection;
import javax.jms.TopicConnectionFactory;
import javax.jms.TopicPublisher;
import javax.jms.TopicSession;
import javax.naming.Context;
import javax.naming.InitialContext;
import javax.naming.NamingException;

public class Client {

    private static final String [] cantanti = {"Jovanotti", "Negramaro", "Ligabue"};

    public static void main(String[] args) {
        if (args.length != 1){
            System.exit(-1);
        }


        Hashtable<String, String> prop = new Hashtable<String, String>();
        prop.put("java.naming.factory.initial" , "org.apache.activemq.jndi.ActiveMQInitialContextFactory");
        prop.put("java.naming.provider.url" , "tcp://127.0.0.1:61616");
        
        prop.put("topic.request", "request");

        try {
            Context context = new InitialContext(prop);

            TopicConnectionFactory factory = (TopicConnectionFactory) context.lookup("TopicConnectionFactory");
            Topic topic = (Topic) context.lookup("request");

            TopicConnection conn = factory.createTopicConnection();
            TopicSession session = conn.createTopicSession(false, Session.AUTO_ACKNOWLEDGE);
            TopicPublisher pub = session.createPublisher(topic);

            MapMessage mess = session.createMapMessage();
            Random random = new Random();

            String richiesta = args[0];

            for(int i = 0; i<20; i++){
                try {
                    Thread.sleep(2*1000);
                    
                } catch (InterruptedException e) {
                    e.printStackTrace();
                    // TODO: handle exception
                }

                mess.setString("type", richiesta);
                if(richiesta.equals("buy")){
                    String cantante = cantanti[random.nextInt(3)];
                    mess.setString("value", cantante);
                    System.out.println("Inviato messaggio: " + richiesta + " value " + cantante);

                }
                else if(richiesta.equals("stats")){
                    mess.setString("value", "sold");
                    System.out.println("Inviato messaggio " + richiesta + " value: SOLD ");
                }

                pub.publish(mess);
            }

            System.out.println("I messaggi sono stati inviati");
            pub.close();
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