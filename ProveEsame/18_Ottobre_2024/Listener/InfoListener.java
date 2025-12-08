/* Info Filter. Implementa la ricezione asincrona sulla JMS Queue info. Alla ricezione di ciascun messaggio,
il listener JMS di Info Filter estrae il contenuto del messaggio, se esso contiene il valore 1, allora scrive il
contenuto del messaggio sul file info.txt (oltre che visualizzarla a video). */

package Listener;

import java.io.FileWriter;
import java.io.IOException;

import javax.jms.JMSException;
import javax.jms.MapMessage;
import javax.jms.Message;
import javax.jms.MessageListener;

public class InfoListener implements MessageListener {

    @Override
    public void onMessage(Message message){

        MapMessage m = (MapMessage) message;

        try {
            String mess = m.getString("messaggioLog");
            int tipo = m.getInt("tipo");

            System.out.println("[Info Listener] - Messaggio ricevuto " + mess + " di tipo " + tipo);

            if(tipo == 1){
                try {
                    FileWriter file = new FileWriter("info.txt", true);
                    file.write("Messaggio " + mess + " di tipo " + tipo);
                    file.close();
                } catch (IOException e) {
                    // TODO: handle exception
                    e.printStackTrace();
                }
            }
        } catch (JMSException e) {
            e.printStackTrace();
            // TODO: handle exception
        }

    }

    
}