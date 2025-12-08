/* Il Client genera 5 thread ognuno dei quali invia 10 misurazioni di
temperatura, invocando il metodo temp (attendendo 1 secondo tra le invocazioni). */

package Java.Client;

import java.util.Random;
import Java.Interface.ITemperature;

public class ClientThread extends Thread {
    private ITemperature temperature;

    public ClientThread(ITemperature temperature) {
        this.temperature = temperature;
    }

    @Override
    public void run() {
        try {
            Random random = new Random();

            for (int i = 0; i < 10; i++) {
                // Generazione valori come da traccia
                // Valore float casuale
                float valore = 20 + random.nextFloat() * 15; // Es. tra 20 e 35
                
                // Tipo int tra 0 e 2
                int tipo = random.nextInt(3);

                System.out.println("[ClientThread " + this.getId() + "] Invio: " + valore + " Tipo: " + tipo);
                
                // Invocazione remota
                temperature.temp(valore, tipo);

                // Attesa 1 secondo
                Thread.sleep(1000);
            }
        } catch (InterruptedException e) {
            e.printStackTrace();
        }
    }
}