/* Temperature Server. Il metodo temp avvia un processo produttore, il quale inserisce in una coda
(thread-safe) una stringa che concatena sia la stringa del parametro valore che l'intero del parametro tipo 
(ad es., 21.5-HIGH). */

package Java.Server;

import Java.Interface.ITemperature;
import Java.Coda.Coda;

public class TemperatureImpl implements ITemperature{
    private Coda coda;

    public TemperatureImpl(Coda c){
        this.coda = c;
    }

    @Override
    public void temp(float valore, int tipo){
        /*Formattazione stringa come richiesto (valore-tipo).*/

        String StringType = "";
        if(tipo == 0){
            StringType = "Low";
        }else if(tipo == 1){
            StringType = "Mid";
        }else if (tipo == 2) {
            StringType = "High";
        }else{
            StringType = "Sconosciuto";
        }

        // Concatena valore e tipo
        String data = valore + "-" + StringType;

        System.out.println("[Temperature Impl] - Inserimento in coda " + data);
        coda.inserisci(data);
    }
    
}
