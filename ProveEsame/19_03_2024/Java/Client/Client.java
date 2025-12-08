/*Client. Componente Java che genera richieste di tipo buy o stats, sotto forma di messaggi JMS. 
Client attende 2 secondi tra le richieste, e genera un totale di 20 richieste. Per ogni richiesta, 
Client genera un MapMessage composto da due campi: type, che conterrà il tipo di richiesta (cioè 
buy o stats), e value, che conterrà una Stringa scelta a caso tra Jovanotti, Ligabue, Negramaro. 
nel caso di type pari a buy, e la Stringa Sold nel caso di type pari a stats. Il MapMessage è poi 
inviato sul topic request. Il tipo di richiesta è fornito da terminale. Ad esempio: java 
nomepackage.Client buy*/

package Java.Client;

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

    private static final String[] cantanti = {"Jovanotti", "Ligabue", "Negramaro"};
    
    public static void main(String[] args) {
        if(args.length != 1){
            System.out.println("Inserire tipo di operazione stats o buy");
            System.exit(-1);
        }

        Hashtable <String, String> prop = new Hashtable<String, String>();

        prop.put("java.naming.factory.initial", "org.apache.activemq.jndi.ActiveMQInitialContextFactory");
        prop.put("java.naming.provider.url", "tcp://127.0.0.1:61616");

        prop.put("topic.request","request");

        try {
            Context context = new InitialContext(prop);
            TopicConnectionFactory factory = (TopicConnectionFactory) context.lookup("TopicConnectionFactory");

            Topic reqTopic = (Topic) context.lookup("request");

            TopicConnection conn = factory.createTopicConnection();
            TopicSession session = conn.createTopicSession(false, Session.AUTO_ACKNOWLEDGE);

            TopicPublisher pub = session.createPublisher(reqTopic);

            Random random = new Random();
            String type = args[0];

            for (int i = 0; i<20; i++){
                MapMessage m = session.createMapMessage();

                try {
                    Thread.sleep(2*1000);
                } catch (InterruptedException e) {
                    // TODO: handle exception
                    e.printStackTrace();
                }

                m.setString("type", type);
                if(type.equals("buy")){
                    String value = cantanti[random.nextInt(3)];
                    m.setString("value", value);
                    System.out.println("[Client] - Inviato messaggio di " + type + ' ' + value);
                }
                else if(type.equals("stats")){
                    m.setString("value", "sold");
                    System.out.println("[Client] - Inviato messaggio" + type + "di sold");
                }

                pub.publish(m);
                

            }
            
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
