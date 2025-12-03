package Client;
import java.io.BufferedInputStream;
import java.io.BufferedOutputStream;
import java.io.DataInputStream;
import java.io.DataOutputStream;
import java.io.IOException;
import java.net.Socket;
import java.net.UnknownHostException;

import Interface.LoggingInterface;

public class LoggingProxy implements LoggingInterface{
    private int port;
    private String host = "localhost";

    public LoggingProxy(int port){
        this.port=port;
    }

    @Override
    public void log(String messaggioLog, int tipo){
        try{
            Socket socket = new Socket(host, port);

            DataInputStream in = new DataInputStream(new BufferedInputStream(socket.getInputStream()));
            DataOutputStream out = new DataOutputStream(new BufferedOutputStream(socket.getOutputStream()));

            out.writeUTF(messaggioLog);
            out.writeInt(tipo);
            out.flush();

            String response = in.readUTF();
            System.out.println("[Proxy] - Ricevuto: " + response);

            out.close();
            in.close();
            socket.close();


        }catch (UnknownHostException e){
            e.getStackTrace();
        }
        catch(IOException e){
            e.getStackTrace(); 
        }
    }
    
}
