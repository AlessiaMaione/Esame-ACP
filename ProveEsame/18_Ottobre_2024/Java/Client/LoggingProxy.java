/*Service. E’ un client che genera le entry di log da inviare al Logging Server. L'invio di una entry di log
consiste nella invocazione del metodo void log(String, int) specificato nell'interfaccia ILogging. La
richiesta è caratterizzata da 1) messaggioLog (String), ossia il messaggio della entry di log, 2) tipo (int),
ossia la tipologia di entry di log (0 = DEBUG, 1 = INFO, 2 = ERROR). Il Client genera 10 entry di log,
invocando il metodo log per ogni entry (attendendo 1 secondo tra le invocazioni). Per ciascuna entry,
tipo è generato in maniera casuale scegliendo un interno tra 0 e 2 (estremi inclusi), mentre
messaggioLog è generato in maniera casuale scegliendo tra success o checking se il tipo è 0 o 1, e tra
fatal o exception se il tipo è pari a 2. */

package Java.Client;


import java.io.BufferedInputStream;
import java.io.BufferedOutputStream;
import java.io.DataInputStream;
import java.io.DataOutputStream;
import java.io.IOException;
import java.net.Socket;
import java.net.UnknownHostException;

import Java.Interface.LoggingInterface;

public class LoggingProxy implements LoggingInterface{
    private String host = "localhost";
    private int port;

    public LoggingProxy(int port){
        this.port = port;
    }

    @Override
    public void log(String messaggioLog, int tipo){
        try {
            Socket s = new Socket(host, port);
            DataInputStream in = new DataInputStream(new BufferedInputStream(s.getInputStream()));
            DataOutputStream out = new DataOutputStream(new BufferedOutputStream(s.getOutputStream()));

            out.writeUTF(messaggioLog);
            out.writeInt(tipo);
            out.flush();

            String response = in.readUTF();
            System.out.println("[Proxy] - Ricevuto " + response);

            out.close();
            in.close();
            s.close();


            
        } catch (UnknownHostException e) {
            e.printStackTrace();
            // TODO: handle exception
        }catch(IOException e){
            e.printStackTrace();
        }
    }



    
}
