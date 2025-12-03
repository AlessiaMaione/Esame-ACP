package Server;

public class LoggingServer {
    public static void main(String[] args) {
        if(args.length != 1){
            System.out.println(-1);
        }

        int port = Integer.valueOf(args[0]);
        LoggingImpl skeleton = new LoggingImpl(port);
        skeleton.run_skeleton();
    }
    
}
