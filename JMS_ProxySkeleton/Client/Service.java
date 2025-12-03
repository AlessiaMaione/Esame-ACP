package Client;

import java.util.Random;

import Interface.LoggingInterface;

public class Service {

    private static LoggingInterface proxy;
    private static final String[] messaggi = {"success", "checking", "fatal", "exception"};
   
    public static void main(String[] args) {
        if(args.length != 1){
            System.exit(-1);
        }

        int port = Integer.valueOf(args[0]);
        proxy = new LoggingProxy(port);

        Random random = new Random();
        String messaggioLog = null;

        for(int i = 0; i<20; i++){
            int tipo = random.nextInt(3);
            if(tipo == 0 || tipo ==1){
                messaggioLog = messaggi[random.nextInt(2)];
            }
            else if(tipo == 2){
                messaggioLog = messaggi[random.nextInt(2)+2];
            }

            proxy.log(messaggioLog, tipo);
            System.out.println("Invocato metodo log " + messaggioLog + " di tipo " + tipo);

            try {
                Thread.sleep(1000);
            } catch (InterruptedException e) {
                // TODO: handle exception
                e.printStackTrace();
            }
        }
        
    }
    
}
