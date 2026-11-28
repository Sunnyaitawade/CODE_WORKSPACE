package part1_thread_basics;
// Runnable interface implementation
public class ByRunnableInterface implements Runnable{
    @Override
    public void run() {
        System.out.println("Code executed by RunnableInterface And Thread Name ::"+Thread.currentThread().getName());
    }
}
