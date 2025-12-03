package Receiver;

import java.io.FileNotFoundException;
import java.io.FileWriter;
import java.io.IOException;

import javax.jms.JMSException;
import javax.jms.MapMessage;
import javax.jms.Message;
import javax.jms.MessageListener;


public class InfoListener implements MessageListener{

    @Override
    public void onMessage(Message message){
        MapMessage m = (MapMessage) message;

        try{
            String mess = m.getString("messaggioLog");
            int tipo = m.getInt("tipo");

            System.out.println("[Info Listener] - Ricevuto: " + mess + " di tipo " + tipo);
            String type = tipomess(tipo);

            if(tipo ==1){
                try{
                    FileWriter file = new FileWriter("info.txt", true);
                    file.write(mess + ' ' + type);
                    file.close();

                }catch(FileNotFoundException e){
                    e.printStackTrace();
                }catch(IOException e){
                    e.printStackTrace();
                }

                System.out.println("[Info Listener] - " + mess + ' ' + type);
            }

        }catch(JMSException e){
            e.printStackTrace();
        }
    }

    public String tipomess(int tipo){
        if(tipo == 0){
            return "Debug";
        }
        else if (tipo == 1) {
            return "Info";
        }
        else if (tipo ==2){
            return "Error";
        }
        else{
            return "Tipo non riconosciuto";
        }
    }
    
}
