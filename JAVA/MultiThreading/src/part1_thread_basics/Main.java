package part1_thread_basics;


public class Main {
    public static void main(String[] args) {
       System.out.println(" Demo:: Current Thread Name ::"+Thread.currentThread().getName());
       ByRunnableInterface byRunnableInterface = new ByRunnableInterface();
       Thread t1 = new Thread(byRunnableInterface);
       t1.start();

        ByExtendingThreadClass  byExtendingThreadClass = new ByExtendingThreadClass();
        byExtendingThreadClass.start();

    }
}