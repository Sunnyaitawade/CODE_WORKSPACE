package part3_advanced_thread_concepts.partC_ThreadDeamon;

public class Main {
    public static void main(String[] args){
       SharedResources sharedResources = new SharedResources();
        Thread thread1=new Thread(()->{
            System.out.println("Thread1 started calling produce method");
            sharedResources.produce();
        });

        thread1.setDaemon(true);
        thread1.start();
        System.out.println("Main End Thread Name:"+Thread.currentThread().getName());

    }
}
