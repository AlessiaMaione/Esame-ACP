/* Ogni thread invoca 4 volte il metodo deploy e una volta stop_all. */

package Java;

import java.util.Random;

public class ClientThread extends Thread {
    private Client c;
    String tipi[] = {"gpu-bound", "real-time"}; // Attenzione ai nomi esatti richiesti dalla traccia

    public ClientThread(Client c) {
        this.c = c;
    }

    public void run() {
        Random random = new Random();
        
        // 4 Deploy
        for (int i = 0; i < 4; i++) {
            String tipo = tipi[random.nextInt(2)];
            int id = random.nextInt(100);
            String name = "task" + id;
            
            System.out.println("[Client Thread] - Invoco deploy: " + id + " " + name + " " + tipo);
            c.deploy(id, name, tipo);

            try {
                Thread.sleep(1000);
            } catch (InterruptedException e) {
                e.printStackTrace();
            }
        }

        // 1 Stop All
        String type = tipi[random.nextInt(2)];
        System.out.println("[Client Thread] - Invoco stop_all: " + type);
        c.stop_all(type);
    }
}