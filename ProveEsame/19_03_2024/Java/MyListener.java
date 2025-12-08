package Java;

import java.io.FileWriter;
import java.io.IOException;

import javax.jms.JMSException;
import javax.jms.MapMessage;
import javax.jms.Message;
import javax.jms.MessageListener;
import javax.jms.TextMessage;
import javax.jms.Topic;
import javax.jms.TopicPublisher;
import javax.jms.TopicSession;

public class MyListener implements MessageListener{
    TopicSession session;
    Topic TopicStats;
    Topic TopicTic;
    TopicPublisher pubTic;
    TopicPublisher pubStats;

    public MyListener(TopicSession session, Topic TopicStats, Topic TopicTic){
        this.session = session;
        this.TopicStats = TopicStats;
        this.TopicTic = TopicTic;

        try {
            this.pubTic = session.createPublisher(TopicTic);
            this.pubStats = session.createPublisher(TopicStats);


        } catch (JMSException e) {
            // TODO: handle exception
            e.printStackTrace();
        }
    }

    @Override
    public void onMessage(Message message){
        String type = null;
        String value = null;

        MapMessage m = (MapMessage) message;

        try {
            type = m.getString("type");
            value = m.getString("value");

            TextMessage t = session.createTextMessage();

            if(type.equals("sold")){
                t.setText(value);
                pubStats.publish(t);
                System.out.println("[Listener] - Pubblicato messaggio " + value + " sul topic stats");

            }
            else if(type.equals("buy")){
                try {
                    FileWriter file = new FileWriter("tickets.txt", true);
                    file.write("Artist " + value + '\n');
                    file.close();
                } catch (IOException e) {
                    // TODO: handle exception
                    e.printStackTrace();
                }

                t.setText(value);
                pubTic.publish(t);
                System.out.println("[Listener] - Pubblicato " + value + " sul topic tickets");
            }

            else{
                System.out.println("[Listener] - Campo non trovato");
            }

        } catch (JMSException e) {
            // TODO: handle exception
            e.printStackTrace();
        }
        

    }
    
}
