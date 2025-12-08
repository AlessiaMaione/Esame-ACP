/*Service. E’ un client che genera le entry di log da inviare al Logging Server. L'invio di una entry di log
consiste nella invocazione del metodo void log(String, int) specificato nell'interfaccia ILogging. La
richiesta è caratterizzata da 1) messaggioLog (String), ossia il messaggio della entry di log, 2) tipo (int),
ossia la tipologia di entry di log (0 = DEBUG, 1 = INFO, 2 = ERROR). Il Client genera 10 entry di log,
invocando il metodo log per ogni entry (attendendo 1 secondo tra le invocazioni). Per ciascuna entry,
tipo è generato in maniera casuale scegliendo un interno tra 0 e 2 (estremi inclusi), mentre
messaggioLog è generato in maniera casuale scegliendo tra success o checking se il tipo è 0 o 1, e tra
fatal o exception se il tipo è pari a 2. */

package Java.Client;

import java.util.Random;

import Java.Interface.LoggingInterface;

public class Service {
    private static LoggingInterface proxy;
    private static String [] messaggi= {"success", "checking", "fatal", "exception"};

    public static void main(String[] args) {
        if(args.length != 1){
            System.out.println("[Service] - Inserire numero di porto");
            System.exit(-1);
        }

        int port = Integer.valueOf(args[0]);

        proxy = new LoggingProxy(port);
        Random random = new Random();
        String messagioLog = null;

        for (int i = 0; i<10; i++){
            int tipo = random.nextInt(3);

            if(tipo == 0 || tipo == 1){
                messagioLog = messaggi[random.nextInt(2)];
            }
            else if(tipo ==2){
                messagioLog = messaggi[random.nextInt(2)+2];
            }

            proxy.log(messagioLog, tipo);

            try {
                Thread.sleep(1000);
            } catch (InterruptedException e) {
                e.printStackTrace();
                // TODO: handle exception
            }
        }
    }

    
}
