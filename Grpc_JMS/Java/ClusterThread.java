package Java;

import java.util.StringTokenizer;

import javax.jms.JMSException;
import javax.jms.Session;
import javax.jms.TextMessage;
import javax.jms.Topic;
import javax.jms.TopicConnection;
import javax.jms.TopicPublisher;
import javax.jms.TopicSession;
import javax.naming.NamingException;

import io.grpc.stub.StreamObserver;

public class ClusterThread extends Thread {
    private TopicConnection conn;
    private Topic GPUTopic;
    private Topic RTTopic;
    private String request;
    private StreamObserver<StringMessage> responseObserver;

    public ClusterThread(TopicConnection conn, Topic GPUTopic, Topic RTTopic, String request, StreamObserver<StringMessage> responseObserver){
        this.GPUTopic = GPUTopic;
        this.RTTopic = RTTopic;
        this.conn = conn;
        this.request = request;
        this.responseObserver = responseObserver;
    }

    public void run(){
        int id =0;
        String name = null;
        String type = null;

        try {
            TopicSession session = conn.createTopicSession(false, Session.AUTO_ACKNOWLEDGE);
            TopicPublisher pubGPU = session.createPublisher(GPUTopic);
            TopicPublisher pubRT = session.createPublisher(RTTopic);

            TextMessage TextMess = session.createTextMessage();

            StringTokenizer tok = new StringTokenizer(request, "-");
            String op = tok.nextToken();

            if(op.equals("deploy")){
                id = Integer.valueOf((tok.nextToken()));
                name = tok.nextToken();
                type = tok.nextToken();

                String msg_to_send = op + '-' + id + '-' + '-' + name + '-' + type;
                TextMess.setText(msg_to_send);
                System.out.println("[Cluster Thread] - Inviato " + msg_to_send);
            }
            else if (op.equals("stop_all")){
                type = tok.nextToken();
                TextMess.setText(op);
                System.out.println("[Cluster Thread] - Inviato " +op);
            }

            if(type.equals("gpuboubd")){
                pubGPU.send(TextMess);
                System.out.println("[Cluster Thread] - Pubblicato sul topic " + pubGPU.getDestination());
            }
            else if(type.equals("realtime")){
                pubRT.send(TextMess);
                System.out.println("[Cluster Thread] - Pubblicato sul topic " +pubRT.getDestination());
            }

            responseObserver.onNext(StringMessage.new Builder()
                                                    .setMess()
                                                    .build());
            responseObserver.onCompleted();

            pubGPU.close();
            pubRT.close();
            session.close();

        } catch (NamingException e) {
            e.printStackTrace();
            // TODO: handle exception
        }catch(JMSException e){
            e.printStackTrace();
        }
    }
    
}
