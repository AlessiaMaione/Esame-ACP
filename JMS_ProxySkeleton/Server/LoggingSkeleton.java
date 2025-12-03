package Server;
import java.io.BufferedInputStream;
import java.io.BufferedOutputStream;
import java.io.DataInputStream;
import java.io.DataOutputStream;
import java.io.IOException;
import java.net.ServerSocket;
import java.net.Socket;


import Interface.LoggingInterface;

public abstract class LoggingSkeleton implements LoggingInterface{
    private int port;

    public LoggingSkeleton(int port){
        this.port = port;
    }

    public void run_skeleton(){
        ServerSocket server;

        try {
            server = new ServerSocket(port);

            while (true) {
                Socket socket = server.accept();
                DataInputStream in = new DataInputStream(new BufferedInputStream(socket.getInputStream()));
                DataOutputStream out = new DataOutputStream(new BufferedOutputStream(socket.getOutputStream()));

                String mess = in.readUTF();
                int tipo = in.readInt();

                log(mess, tipo);

                System.out.println("[Skeleton] - Messaggio Log: " + mess + " di tipo " + tipo);
                out.writeUTF(mess);
                out.flush();

                out.close();
                in.close();
                socket.close();
                
            }

        } catch (IOException e) {
            e.printStackTrace();
        }

    }

    
}
