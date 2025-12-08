/* Temperature. E' un client multithread Java che genera misurazione di temperatura da inviare al
Temperature Server. L'invio di una misurazione consiste nella invocazione del metodo void temp(float
t, int type) specificato nell'interfaccia Temperature. La richiesta è caratterizzata da 1) valore (float),
ossia il valore di temperatura, 2) tipo (int), ossia il livello di severità (0=LOW, 1=MID, 2=HIGH). */

package Java.Interface;

public interface ITemperature {
    public void temp(float valore, int tipo);
}