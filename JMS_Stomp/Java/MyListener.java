package Java;

import java.io.FileNotFoundException;
import java.io.FileOutputStream;
import java.io.PrintStream;

import javax.jms.JMSException;
import javax.jms.MessageListener;
import javax.jms.Topic;
import javax.jms.TopicPublisher;
import javax.jms.TopicSession;
import javax.jms.MessageListener;
import javax.jms.Message;
import javax.jms.TextMessage;
import javax.jms.MapMessage;

public class MyListener implements MessageListener{
    private TopicSession topicSession;
    private Topic topicTicket;
    private Topic topicStats;
    private TopicPublisher pubTicket;
    private TopicPublisher pubStat;

    public MyListener(TopicSession topicSession, Topic topicTicket, Topic topicStats){
        this.topicSession = topicSession;
        this.topicTicket = topicTicket;
        this.topicStats = topicStats;

        try{
            pubTicket = topicSession.createPublisher(topicTicket);
            pubStat = topicSession.createPublisher(topicStats);
        }catch(JMSException e){
            e.printStackTrace();
        }

    }

    @Override
    public void onMessage(Message message){
        String type = null;
        String value = null;

        MapMessage m = (MapMessage) message;

        try{

            type = m.getString("type");
            value = m.getString("value");

            TextMessage t = topicSession.createTextMessage();

            if(type.equals("stats")){
                t.setText(value);
                pubStat.publish(t);
                System.out.println("Inviato " + value + "sul topic stats");

            }else if (type.equals("buy")){
                try{
                    PrintStream filStream = new PrintStream(new FileOutputStream("tickets.txt", true));
                    PrintStream conslStream = System.out;
                    System.setOut(filStream);
                    System.out.println("Artist " + value);
                    System.out.close();
                    System.setOut(conslStream);

                }catch (FileNotFoundException e){
                    e.printStackTrace();
                }

                t.setText(value);
                pubTicket.publish(t);
                System.out.println("Inviato " + value + " sul topic Tickets");
                
            }
            else{
                System.out.println("Campo non trovato");
            }

        }catch(JMSException e){
            e.printStackTrace();
        }
    }

    
}
