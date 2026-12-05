package part3_advanced_thread_concepts.partA_ThreadJoin;

public class Main {
    public static void main(String[] args){

        System.out.println("Main Started Thread Name:"+Thread.currentThread().getName());
        SharedResources producer = new SharedResources();

        try{
            Thread thread1 = new Thread(()->{
                System.out.println("Thread1 started calling produce method");
                producer.produce();

            } );
            thread1.start();
            thread1.join();

        } catch (InterruptedException e) {
            throw new RuntimeException(e);
        }
        System.out.println("Main End Thread Name:"+Thread.currentThread().getName());
    }
}
