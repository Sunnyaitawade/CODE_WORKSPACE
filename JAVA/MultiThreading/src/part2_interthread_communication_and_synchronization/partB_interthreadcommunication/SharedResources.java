package part2_interthread_communication_and_synchronization.partB_interthreadcommunication;

public class SharedResources {

    public boolean isItemAvailable=false;

    //Each object of class is one monitorLock:: 1 object = 1 Monitor Lock
    //To add monitor lock we need to use synchronized on method or block
    public synchronized void produceItem(){
        isItemAvailable=true;
        System.out.println("Item added by Thread::"+Thread.currentThread().getName()+" and invoking all threads which are waiting ");
        notify();
    }


    public synchronized void consumeItem(){
        System.out.println("ConsumingItem method invoked by Thread::"+Thread.currentThread().getName());

        //using while loop to avoid spurious wake up . sometimes because of system noise
        while(isItemAvailable){
            try {
                wait(); //it releases all monitor lock
            } catch (InterruptedException ignored) {}
        }
        System.out.println("Item consumed by Thread::"+Thread.currentThread().getName());
        isItemAvailable=false;
    }
}
