package Server;

import javax.jms.Queue;
import javax.jms.JMSException;
import javax.jms.MapMessage;
import javax.jms.QueueConnection;
import javax.jms.QueueSender;
import javax.jms.QueueSession;
import javax.jms.Session;

public class WorkerThread extends Thread {
    private QueueConnection conn;
    private Queue queueError;
    private Queue queueInfo;
    private  String messaggioLog;
    private int tipo;
    

    public WorkerThread(QueueConnection conn, Queue queueError, Queue queueInfo, String messaggioLog, int tipo){
        this.tipo = tipo;
        this.conn = conn;
        this.queueError = queueError;
        this.queueInfo = queueInfo;
        this.messaggioLog = messaggioLog;
    }

    public void run(){
        try{
            QueueSession session = conn.createQueueSession(false, Session.AUTO_ACKNOWLEDGE);
            
            QueueSender Errorsender = session.createSender(queueError);
            QueueSender Infosender = session.createSender(queueInfo);

            MapMessage mess = session.createMapMessage();

            mess.setString("messaggioLog", messaggioLog);
            mess.setInt("tipo", tipo);

            if (tipo == 2){
                Errorsender.send(mess);
                System.out.println("[Threads] - Inviato messaggio " + mess + " sulla coda error");
            }else{
                Infosender.send(mess);
                System.out.println("[Threads] - Inviato messaggio " + mess + " sulla coda info");
            }

            Errorsender.close();
            Infosender.close();
            session.close();

        }catch (JMSException e){
            e.printStackTrace();
        }
    }
}
