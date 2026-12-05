package part3_advanced_thread_concepts.partA_ThreadJoin;

public class SharedResources {

    public synchronized void produce() {
        System.out.println("Lock acquired by Producer Thread " + Thread.currentThread().getName());
        try{
            Thread.sleep(5000);

        } catch (InterruptedException e) {
            throw new RuntimeException(e);
        }

        System.out.println("Lock released by Producer Thread " + Thread.currentThread().getName());

    }

}
