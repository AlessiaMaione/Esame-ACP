/*Error Checker. Implementa la ricezione asincrona sulla JMS Queue error e prevede come parametro di avvio (da terminale)
una stringa tra fatal o exception. Alla ricezione di ciascun messaggio, il listener JMS di Error Checker estrae il
contenuto del messaggio, verifica se esso contiene la stringa ricevuta in input e, in caso affermativo,
scrive su file (error.txt) e stampa a video il messaggio appena ricevuto */

package Listener;

import java.io.FileWriter;
import java.io.IOException;

import javax.jms.JMSException;
import javax.jms.MapMessage;
import javax.jms.Message;
import javax.jms.MessageListener;

public class ErrorListener implements MessageListener {
    private String filtro;

    public ErrorListener(String filtro){
        this.filtro = filtro;

    }


    @Override
    public void onMessage(Message message){
        MapMessage m = (MapMessage) message;

        try {
            String mess = m.getString("messaggioLog");
            int tipo = m.getInt("tipo");

            System.out.println("[Error Listener] - Ricevuto " + mess + " di tipo " + tipo);

            // contains() Serve a verificare se una stringa contiene al suo interno una specifica sequenza di caratteri
            if (mess.contains(filtro)){
                try {
                    FileWriter file = new FileWriter("error.txt", true);
                    file.write("Messaggio " +  mess + " " + tipo + '\n');
                    file.close();
                } catch (IOException e) {
                    // TODO: handle exception
                    e.printStackTrace();
                }

                System.out.println("[Error Listener] - Effettuata scrittura su file");

            }
        } catch (JMSException e) {
            // TODO: handle exception
            e.printStackTrace();
        }
    }
    
}
