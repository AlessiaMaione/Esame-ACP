/*Logging Server. Fornisce l’interfaccia ILogging e il relativo metodo void log( String, int ).
Il metodo log avvia un thread, il quale inserisce sia la stringa che il campo intero in un MapMessage JMS.
Il messaggio viene scritto nella JMS Queue error se il messaggio contiene il tipo pari a 2, nella JMS
Queue info negli altri casi. Il metodo void log( String, int ) deve essere eseguito un mutua esclusione. */

package Java.Server;

import java.io.BufferedInputStream;
import java.io.BufferedOutputStream;
import java.io.DataInputStream;
import java.io.DataOutputStream;
import java.io.IOException;
import java.net.ServerSocket;
import java.net.Socket;

import Java.Interface.LoggingInterface;

public abstract class LoggingSkeleton implements LoggingInterface{
    private int port;
    
    public LoggingSkeleton(int port){
        this.port = port;
    }

    public void run_skeleton(){
        try {
            ServerSocket server = new ServerSocket(port);
            System.out.println("[Skeleton] - Socket in ascolto sul port " + port);

            while (true){
                Socket s = server.accept();
                DataInputStream in = new DataInputStream(new BufferedInputStream(s.getInputStream()));
                DataOutputStream out = new DataOutputStream(new BufferedOutputStream(s.getOutputStream()));

                String mess = in.readUTF();
                int tipo = in.readInt();

                log(mess, tipo);

                System.out.println("[Skeleton] - Inviato messaggio " + mess + " di tipo " + tipo);

                out.writeUTF("ACK");
                out.flush();

                in.close();
                out.close();
                s.close();
            }

        } catch (IOException e) {
            // TODO: handle exception
            e.printStackTrace();

        }

    
    }
    
}
