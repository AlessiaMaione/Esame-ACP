package Java.Coda;

/* Implementazione della coda circolare
    Gestisce l'array sottostante e i puntatori head/tail */

public class CodaCircolare implements Coda{
    private String data[];  //Array fiisco che contiene i dati
    private int size;       //Dimensione massima della coda (capacità)
    private int elem;       //Numero attuale di eleemnti presenti
    private int tail;       //Indice di dove inserire il prossimo elemento (Coda)
    private int head;       //Indice da cui prelevare il prossimo elemento (Testa)

    //Costruttore che inizializza la coda con la dimensione specificata
    public CodaCircolare(int s){
        size = s; //Imposta la capacità ricevuta come parametro
        elem = 0; //All'inzio la coda è vuota
        data = new String[size]; //Crea l'array della dimensione richiesta
        tail = head = 0; //Inizializza gli indici a 0
    }

    //Restituisce true se la coda è piena
    public boolean full(){
		if ( elem == size )
			return true;
		return false;
	}
	
    // Restituisce true se la coda è vuota
	public boolean empty(){
		if( elem == 0)
			return true;
		return false;
	}
	
    // getter per la dimensione
	public int getSize(){
		return size;
	}
	
    // Inserisce un elemento nella coda
    public void inserisci(String i){
        //Inserimento in posizione
        data[tail % size] = i;
        
        elem ++; //Incremento contatore elementi

        System.out.println("Inserito " + i);
        tail ++; //Avanza puntatore tail
    }

    //Preleva un elemento dalla coda
    public String preleva(){
        // Prelievo dalla posizione
        String x = data[head % size];

        //Decrementa il contatore elementi
        elem --;

        System.out.println("Prelevato " + x);
        //Avanza puntatore head
        head ++;
        return x;
    }

    
}
