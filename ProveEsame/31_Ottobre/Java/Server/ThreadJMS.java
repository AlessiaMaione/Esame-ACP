/* I dati inseriti dalla coda, sono consumati da un thread consumatore avviato al lancio del Temperature Server. 
Quando un nuovo dato è disponibile nella coda, il thread consumatore preleva la stringa e la inserisce in un
messaggio STOMP. Il messaggio viene scritto nella STOMP Queue low, mid, oppure high in accordo
alla severità della misurazione. */

package Java.Server;

import javax.jms.*;
import Java.Coda.Coda;

public class ThreadJMS extends Thread {
    private QueueSession session;
    private QueueSender lowSender;
    private QueueSender midSender;
    private QueueSender highSender;
    private Coda coda;

    // Ricevo già la sessione e le code, oppure creo i sender qui.
    // Per pulizia, passo sessione e code e creo i sender nel costruttore.
    public ThreadJMS(Coda coda, QueueSession session, Queue qLow, Queue qMid, Queue qHigh) {
        this.coda = coda;
        this.session = session;
        try {
            this.lowSender = session.createSender(qLow);
            this.midSender = session.createSender(qMid);
            this.highSender = session.createSender(qHigh);
        } catch (JMSException e) {
            e.printStackTrace();
        }
    }

    @Override
    public void run() {
        try {
            System.out.println("[ThreadJMS] Consumatore avviato...");

            while (true) {
                // 1. Preleva dalla coda (bloccante)
                String mess = coda.preleva();
                System.out.println("[ThreadJMS] Prelevato: " + mess);
                
                // 2. Parsing (Es. "25.5-HIGH")
                String[] parts = mess.split("-");
                // Attenzione: se il formato è sbagliato potrebbe lanciare eccezione, 
                // in un esame reale meglio un try-catch interno o controllo lunghezza.
                String tipo = parts[1]; 

                // 3. Creazione Messaggio
                TextMessage message = session.createTextMessage(mess);

                // 4. Instradamento e Invio
                if (tipo.equals("LOW")) {
                    lowSender.send(message);
                    System.out.println("[ThreadJMS] Inviato su LOW: " + mess);
                } else if (tipo.equals("MID")) {
                    midSender.send(message);
                    System.out.println("[ThreadJMS] Inviato su MID: " + mess);
                } else if (tipo.equals("HIGH")) {
                    highSender.send(message);
                    System.out.println("[ThreadJMS] Inviato su HIGH: " + mess);
                } else {
                    System.out.println("[ThreadJMS] Tipo sconosciuto, scartato: " + tipo);
                }
            }
        } catch (JMSException e) {
            e.printStackTrace();
        }
    }
}