/*Logging Server. Fornisce l’interfaccia ILogging e il relativo metodo void log( String, int ).
Il metodo log avvia un thread, il quale inserisce sia la stringa che il campo intero in un MapMessage JMS.
Il messaggio viene scritto nella JMS Queue error se il messaggio contiene il tipo pari a 2, nella JMS
Queue info negli altri casi. Il metodo void log( String, int ) deve essere eseguito un mutua esclusione. */

package Java.Server;

import javax.jms.JMSException;
import javax.jms.MapMessage;
import javax.jms.Queue;
import javax.jms.QueueConnection;
import javax.jms.QueueSender;
import javax.jms.QueueSession;
import javax.jms.Session;

public class LoggingThread extends Thread{
    private QueueConnection conn;
    private Queue ErrorQ;
    private Queue InfoQ;
    private String messaggioLog;
    private int tipo;

    public LoggingThread(QueueConnection conn, Queue ErrorQ, Queue InfoQ, String messaggioLog, int tipo){
        this.conn = conn;
        this.ErrorQ = ErrorQ;
        this.InfoQ = InfoQ;
        this.messaggioLog = messaggioLog;
        this.tipo = tipo;
    }

    @Override
    public void run(){
        try {
            
            QueueSession session = conn.createQueueSession(false, Session.AUTO_ACKNOWLEDGE);

            QueueSender ErrorSender = session.createSender(ErrorQ);
            QueueSender InfoSender = session.createSender(InfoQ);

            MapMessage mess = session.createMapMessage();
            mess.setString("messaggioLog", messaggioLog);
            mess.setInt("tipo", tipo);

            if (tipo == 2){
                ErrorSender.send(mess);
                System.out.println("[Thread] - Inviato " + mess + " sulla coda Error");
            }
            else{
                InfoSender.send(mess);
                System.out.println("[Thread] - Inviato " + mess + " sulla coda info");
            }

            ErrorSender.close();
            InfoSender.close();
            session.close();

        } catch (JMSException e) {
            // TODO: handle exception
            e.printStackTrace();
        }

    }

    

    
}
