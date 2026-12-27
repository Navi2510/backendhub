public class FlagDemo {
    public static void main(String[] args) {
        Thread me = Thread.currentThread();
        me.interrupt();
        System.out.println(me.isInterrupted() + " " + me.isInterrupted());
        System.out.println(Thread.interrupted() + " " + Thread.interrupted());
    }
}
