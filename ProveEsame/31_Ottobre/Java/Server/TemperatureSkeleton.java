/* Il candidato utilizzi il pattern proxy-skeleton con socket UDP per la comunicazione tra Service e
Temperature Server. A tal fine, il candidato predisponga le opportune interfacce e le classi Proxy-Skeleton. 
Si utilizzi skeleton per delega per il Temperature Server. */

   package Java.Server;

   import java.io.IOException;
   import java.net.DatagramPacket;
   import java.net.DatagramSocket;
   import Java.Interface.ITemperature;
   
   public class TemperatureSkeleton implements ITemperature {
       
       // DELEGA: Riferimento all'implementazione reale
       private ITemperature service;
       private int port;
   
       public TemperatureSkeleton(ITemperature service, int port) {
           this.service = service;
           this.port = port;
       }
   
       // Metodo dell'interfaccia (Upcall locale)
       @Override
       public void temp(float valore, int tipo) {
           service.temp(valore, tipo);
       }
   
       public void run_Skeleton() {
           DatagramSocket socket = null;
           try {
               socket = new DatagramSocket(port);
               System.out.println("[Skeleton UDP] - In ascolto sul porto " + port);
   
               while (true) {
                   // Buffer per la richiesta
                   byte[] buffer = new byte[1024]; // 1KB basta e avanza per float+int
                   DatagramPacket request = new DatagramPacket(buffer, buffer.length);
                   
                   // Bloccante
                   socket.receive(request);
   
                   // Lancia il thread worker passando il pacchetto ricevuto
                   // Nota: passo 'this' perché lo Skeleton funge da interfaccia per l'upcall
                   ServerThread thd = new ServerThread(socket, request, this);
                   thd.start();
               }
           } catch (IOException e) {
               e.printStackTrace();
           } finally {
               if (socket != null) socket.close();
           }
       }
   }