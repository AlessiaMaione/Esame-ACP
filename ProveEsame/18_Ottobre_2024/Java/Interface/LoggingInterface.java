/* L'invio di una entry di log consiste nella invocazione del metodo void log(String, int) specificato nell'interfaccia
ILogging. La richiesta è caratterizzata da 1) messaggioLog (String), ossia il messaggio della entry di log, 2) tipo (int),
ossia la tipologia di entry di log (0 = DEBUG, 1 = INFO, 2 = ERROR). */

package Java.Interface;

public interface LoggingInterface {

    public void log(String messaggioLog, int  tipo);
    
}

