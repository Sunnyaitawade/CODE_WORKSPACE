package part3_advanced_thread_concepts.partB_ThreadPriority;

public class Main {
    public static void main(String[] args){
        SharedResources sharedResources = new SharedResources();
        try{
            Thread thread1 = new Thread(()->{
                System.out.println("Thread1 started calling produce method");
                sharedResources.produce();
            });
            thread1.setPriority(10);
            thread1.start();

            System.out.println("Main Thread is waiting to finish thread1 task");
            thread1.join();


        }catch(Exception e){
            e.printStackTrace();
        }
        System.out.println("Main End Thread Name:"+Thread.currentThread().getName());
    }
}
