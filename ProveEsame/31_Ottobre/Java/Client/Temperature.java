/* Temperature. E' un client multithread Java che genera misurazione di temperatura da inviare al
Temperature Server. Il Client genera 5 thread ognuno dei quali invia 10 misurazioni. */

package Java.Client;

import Java.Interface.ITemperature;

public class Temperature {
    public static void main(String[] args) {
        
        if (args.length != 1) {
            System.out.println("Uso: java Temperature <server_port>");
            return;
        }

        String host = "localhost";
        int port = Integer.parseInt(args[0]);

        // Creo un unico proxy condiviso (UDP è connectionless, quindi thread-safe di natura sul socket.send)
        ITemperature proxy = new TemperatureProxy(host, port);

        System.out.println("[Client] - Avvio 5 thread...");

        for (int i = 0; i < 5; i++) {
            ClientThread t = new ClientThread(proxy);
            t.start();
        }
    }
}