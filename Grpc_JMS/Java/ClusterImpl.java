package Java;

import java.util.Hashtable;

import javax.jms.JMSException;
import javax.jms.Topic;
import javax.jms.TopicConnection;
import javax.jms.TopicConnectionFactory;
import javax.naming.Context;
import javax.naming.InitialContext;
import javax.naming.NamingException;
import javax.sound.midi.SysexMessage;

import io.grpc.stub.StreamObserver;

public class ClusterImpl extends ServiceGrpc.ServiceImplBase{

    TopicConnection conn;
    Topic GPUTopic;
    Topic RTTopic;

    public ClusterImpl (){
        Hashtable<String, String> prop = new Hashtable<String, String>();

        prop.put("java.naming.factory.initial" , "org.apache.activemq.jndi.ActiveMQInitialContextFactory");
        prop.put("java.naming.provider.url" , "tcp://127.0.0.1:61616");

        prop.put("topic.gpu", "gpu");
        prop.put("topic.rt", "rl");

        try{
            Context context = new InitialContext(prop);
            TopicConnectionFactory factory = (TopicConnectionFactory) context.lookup("TopicConnectionactory");
            Topic GPUTopic = (Topic) context.lookup("gpu");
            Topic RTTopic = (Topic) context.lookup("rl");

            TopicConnection conn = factory.createTopicConnection();

        }catch(NamingException e){
            e.printStackTrace();
        }catch(JMSException e){
            e.printStackTrace();
        }
        
    }

    @Override
    public void deploy(Task request, StreamObserver<StringMessage> responseObserver){
        int id = (int) request.getid();
        String name = request.getname();
        String type = request.gettype();

        String mess = "deploy-" + id + "-" + name + '-' + type;
        System.out.println("[Deploy Imp] - Invio " + mess);
        ClusterThread t = new ClusterThread(conn, GPUTopic, RTTopic, mess, responseObserver);
        t.start();

    }

    @Override
    public void stop_all(StringMessage request, StreamObserver<StringMessage> responseObserver){
        String mess = "stop_all" + request.getmess();
        System.out.println("[Stop All IMPL] - Invio " + mess);
        ClusterThread t = new ClusterThread(conn, GPUTopic, RTTopic, mess, responseObserver);
        t.start();
    }
}
