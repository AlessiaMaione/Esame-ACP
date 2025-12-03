package Java;

import java.util.Random;

public class ClientThred extends Thread{
    private Client c;
    String tipi [] = {"gpubound", "realtime"};

    public ClientThred(Client c){
        Random random = new Random();
        for (int i =0; i<4; i++){
            String tipo = tipi[random.nextInt(2)];
            System.out.println("[Thread] - Invocazine Deploy");
            c.deploy(i, "task"+i, tipo);

            try{
                Thread.sleep(1000);
            }catch(InterruptedException e){
                e.printStackTrace();
            }
        }

        String type = tipi[random.nextInt(2)];
        System.out.println("[Thread] - Invoco Stop All");
        c.stop_all(type);
    }
    
}
