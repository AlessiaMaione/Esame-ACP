/* Classe di supporto per gestire la coda in modo Thread-Safe (Monitor).
   Implementa la logica Produttore/Consumatore. */

package Java.Coda;

public class CodaWrapper implements Coda{
    protected Coda coda; //Riferimento all'implementazione concreta

    //Costruttore che riceve l'istanza della coda da proteggere
    public CodaWrapper(Coda c){
        this.coda = c;
    }

    
    public boolean empty(){
        return coda.empty();
    }

    //
    public boolean full(){
        return coda.full();
    }

    public int getSize(){
        return coda.getSize();
    }


    //Inserimento sincronizzato (Produttore)
    public void inserisci(String i){
        //Blocco sincronizzato sull'oggetto coda condiviso
        synchronized (coda){
            //se la coda è piena il produttore attende
            while (coda.full()) {
                try {
                    coda.wait(); //rilascia il lock e attende notifica
                } catch (InterruptedException e) {
                    e.printStackTrace();
                }
            }
                //Se c'è spazio inserisce nella coda
                coda.inserisci(i);
                //NOtifica tutti i thread in attesa
                coda.notifyAll();
            
        }
    }

    //Prelievo sincronizzato sull'oggetto coda condiviso
    public String preleva(){

        String x = null;
        //Blocco sincornizzato sull'oggetto coda condiviso
        synchronized (coda){
            //Se la coda è vuota, il consumatore attende
            while (coda.empty()) {
                try {
                    coda.wait(); //Rilascia il lock e attende notifica
                } catch (InterruptedException e) {
                    e.printStackTrace();
                }
            }

                // Se ci sono dati delega il prelievo alla coda circolare
                x = coda.preleva();
                //Notifica tutti i thread in attesa
                coda.notifyAll();

            return x;
        }
    }
    
}
