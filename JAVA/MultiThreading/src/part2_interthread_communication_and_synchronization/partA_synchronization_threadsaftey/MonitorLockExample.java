package part2_interthread_communication_and_synchronization.partA_synchronization_threadsaftey;

public class MonitorLockExample {
    //Each object of class is one monitorLock:: 1 object = 1 Monitor Lock
    //To add monitor lock we need to use synchronized on method or block

    public synchronized void task1(){
        try{
            System.out.println("task1 inside synchronized Method");
            Thread.sleep(10000);
        }catch (InterruptedException e){
           System.out.println(e.getMessage());
        }

    }

   public  void task2 () {
       System.out.println("task2 before synchronized block");
        synchronized (this){
            System.out.println("task2 inside synchronized block");
        }
    }
    public void task3() {
        System.out.println("task3 Normal Method");
    }
}
