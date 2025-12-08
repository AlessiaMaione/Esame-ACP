/* Thread avviato dal Manager per l'invio JMS. Invia un TextMessage sul topic appropriato. */

package Java;

import javax.jms.*;

public class ClusterThread extends Thread {
    private TopicConnection conn;
    private Topic topicGPU;
    private Topic topicRT;
    private String messageStr;
    private String type;

    public ClusterThread(TopicConnection conn, Topic topicGPU, Topic topicRT, String messageStr, String type) {
        this.conn = conn;
        this.topicGPU = topicGPU;
        this.topicRT = topicRT;
        this.messageStr = messageStr;
        this.type = type;
    }

    public void run() {
        try {
            // Creo sessione locale al thread
            TopicSession session = conn.createTopicSession(false, Session.AUTO_ACKNOWLEDGE);
            TopicPublisher pubGPU = session.createPublisher(topicGPU);
            TopicPublisher pubRT = session.createPublisher(topicRT);

            TextMessage t = session.createTextMessage(messageStr);

            if (type.equals("gpu-bound")) {
                pubGPU.publish(t);
                System.out.println("[Thread Cluster] - Pubblicato su GPU: " + messageStr);
            } else if (type.equals("real-time")) {
                pubRT.publish(t);
                System.out.println("[Thread Cluster] - Pubblicato su RT: " + messageStr);
            }

            pubGPU.close();
            pubRT.close();
            session.close();

        } catch (JMSException e) {
            e.printStackTrace();
        }
    }
}