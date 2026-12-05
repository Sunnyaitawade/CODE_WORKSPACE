package part3_advanced_thread_concepts.partB_ThreadPriority;

public class SharedResources {

    public synchronized void produce() {
        try {
            System.out.println("Lock acquired by Producer Thread " + Thread.currentThread().getName());
            Thread.sleep(5000);
            System.out.println("Lock released by Producer Thread " + Thread.currentThread().getName());

        } catch (InterruptedException ignored) {}
    }
}
