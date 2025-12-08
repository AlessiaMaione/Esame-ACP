/* Thread worker per la gestione della richiesta UDP (Unmarshalling e Upcall) */

package Java.Server;

import java.io.ByteArrayInputStream;
import java.io.DataInputStream;
import java.io.IOException;
import java.net.DatagramPacket;
import java.net.DatagramSocket;
import Java.Interface.ITemperature;

public class ServerThread extends Thread {
    private DatagramSocket socket;
    private DatagramPacket packet;
    private ITemperature skeleton; // Uso l'interfaccia per generalità

    public ServerThread(DatagramSocket socket, DatagramPacket packet, ITemperature skeleton) {
        this.socket = socket;
        this.packet = packet;
        this.skeleton = skeleton;
    }

    @Override
    public void run() {
        try {
            // 1. Unmarshalling: Leggo i byte direttamente dal pacchetto
            ByteArrayInputStream bais = new ByteArrayInputStream(packet.getData(), 0, packet.getLength());
            DataInputStream in = new DataInputStream(bais);

            // Leggo la stringa del metodo (protocollo)
            String method = in.readUTF(); 

            if (method.equals("temp")) {
                // Leggo i parametri binari (molto più sicuro dello StringTokenizer!)
                float valore = in.readFloat();
                int tipo = in.readInt();
                
                System.out.println("[ServerThread] Ricevuto: " + valore + ", tipo: " + tipo);

                // 2. Upcall (Delega) -> Chiama TemperatureSkeleton.temp -> Chiama TemperatureImpl.temp
                skeleton.temp(valore, tipo);

                // 3. Invio ACK (Opzionale per void, ma utile per testare)
                // In UDP non c'è connessione, devo creare un pacchetto di risposta
                String response = "ACK";
                byte[] dataResp = response.getBytes();
                
                DatagramPacket reply = new DatagramPacket(
                    dataResp, 
                    dataResp.length, 
                    packet.getAddress(), // IP del mittente
                    packet.getPort()     // Porta del mittente
                );
                
                socket.send(reply);
            }
            
            in.close();

        } catch (IOException e) {
            e.printStackTrace();
        }
    }
}