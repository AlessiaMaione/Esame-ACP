/*Logging Server. Fornisce l’interfaccia ILogging e il relativo metodo void log( String, int ).
Il metodo log avvia un thread, il quale inserisce sia la stringa che il campo intero in un MapMessage JMS.
Il messaggio viene scritto nella JMS Queue error se il messaggio contiene il tipo pari a 2, nella JMS
Queue info negli altri casi. Il metodo void log( String, int ) deve essere eseguito un mutua esclusione. */

package Java.Server;

public class LoggingServer {
    public static void main(String[] args) {
        if(args.length != 1){
            System.out.println("[Server] - Specifica un porto valido");
            System.exit(-1);
        }

        int port = Integer.valueOf(args[0]);
        LoggingImpl loggin = new LoggingImpl(port);
        loggin.run_skeleton();
    }
    
}
