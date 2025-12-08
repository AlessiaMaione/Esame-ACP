/* Il candidato utilizzi il pattern proxy-skeleton con socket UDP per la comunicazione tra Service e
Temperature Server. */

package Java.Client;

import java.io.*;
import java.net.*;
import Java.Interface.ITemperature;

public class TemperatureProxy implements ITemperature {
    private String addr;
    private int port;
    private DatagramSocket socket;

    public TemperatureProxy(String addr, int port) {
        this.addr = addr;
        this.port = port;
        try {
            this.socket = new DatagramSocket();
        } catch (SocketException e) {
            e.printStackTrace();
        }
    }

    @Override
    public void temp(float valore, int tipo) {
        try {
            // 1. Marshalling: Preparo i dati BINARI come se fosse uno stream TCP
            ByteArrayOutputStream baos = new ByteArrayOutputStream();
            DataOutputStream out = new DataOutputStream(baos);

            out.writeUTF("temp");   // Metodo
            out.writeFloat(valore); // Payload 1
            out.writeInt(tipo);     // Payload 2
            out.flush();
            
            byte[] data = baos.toByteArray(); // Ottengo l'array di byte pronto

            // 2. Creazione Pacchetto
            InetAddress address = InetAddress.getByName(addr);
            DatagramPacket packet = new DatagramPacket(data, data.length, address, port);

            // 3. Invio
            socket.send(packet);
            System.out.println("[Proxy] - Inviata richiesta: " + valore + " tipo: " + tipo);

            // 4. Attesa ACK (Opzionale su UDP void, ma l'abbiamo messo nel server)
            byte[] buffer = new byte[1024];
            DatagramPacket reply = new DatagramPacket(buffer, buffer.length);
            socket.receive(reply);
            
            // Per l'ACK (stringa semplice) va bene new String
            String response = new String(reply.getData(), 0, reply.getLength());
            System.out.println("[Proxy] - Ricevuto ACK: " + response);

            // Nota: NON chiudere il socket qui se vuoi riutilizzare il proxy per altre chiamate
            // oppure chiudilo se viene ricreato ogni volta (ma nel main lo creiamo una volta sola).
            
        } catch (IOException e) {
            e.printStackTrace();
        }
    }
}