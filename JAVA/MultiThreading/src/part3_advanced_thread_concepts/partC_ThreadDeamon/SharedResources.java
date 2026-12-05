package part3_advanced_thread_concepts.partC_ThreadDeamon;

public class SharedResources {

    public synchronized void produce(){
        System.out.println("Producer Thread Name:"+Thread.currentThread().getName());
        try{
            System.out.println("Lock acquired by Producer Thread " + Thread.currentThread().getName());
            Thread.sleep(5000);
            System.out.println("Lock released by Producer Thread " + Thread.currentThread().getName());

        }catch(Exception ignored){
        }
    }

    }
