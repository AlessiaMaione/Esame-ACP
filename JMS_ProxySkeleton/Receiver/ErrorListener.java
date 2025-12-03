package Receiver;

import java.io.FileNotFoundException;
import java.io.FileWriter;
import java.io.IOException;

import javax.jms.MapMessage;
import javax.jms.Message;
import javax.jms.MessageListener;
import javax.jms.JMSException;

public class ErrorListener implements MessageListener{

    private String messaggioLog;

    public ErrorListener(String messaggioLog){
        this.messaggioLog = messaggioLog;
    }

    @Override
    public void onMessage(Message message){
        MapMessage m = (MapMessage) message;

        try{
            String mess = m.getString("messaggioLog");
            int tipo = m.getInt("tipo");

            System.out.println("[Error Listener] - Ricevuto " + mess + " di tipo " + tipo);
            String type = tipomess(tipo);

            if(mess.equals(messaggioLog)){
                try{
                    FileWriter file = new FileWriter("error.txt", true);
                    file.write(mess + ' ' + type );
                    file.close();
                }catch(FileNotFoundException e){
                    e.printStackTrace();
                }catch(IOException e){
                    e.printStackTrace();
                }

                System.out.println("[Error Listener] - "  + mess + " " + type);
            }
        }catch (JMSException e){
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
