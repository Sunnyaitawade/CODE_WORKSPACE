package part1_thread_basics;
// Thread class implementation
public class ByExtendingThreadClass extends Thread{
    @Override
    public void run() {
        System.out.println("Code executed by ByExtendingThreadClass And Thread Name ::"+Thread.currentThread().getName());

    }
}
