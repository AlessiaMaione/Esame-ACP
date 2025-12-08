package Java.Coda;

/*Contratto che ogni tipo di coda deve rispettare
  Interfaccia per la gestione della coda */

public interface Coda {
    public void inserisci(String i); //Metodo per aggiungere un elemento 
    public String preleva(); //Estrae e rimuove un elemento, ritorna l'elemento rimosso
    public boolean empty(); // Controlla se la coda è vuota
    public boolean full(); //Controlla se la coda è piena
    public int getSize(); // Restituisce la dimensione massima della coda   
}
