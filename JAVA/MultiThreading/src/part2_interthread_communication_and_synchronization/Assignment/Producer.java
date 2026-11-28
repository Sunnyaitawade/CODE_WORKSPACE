package part2_interthread_communication_and_synchronization.Assignment;

import java.util.function.Consumer;

public class Producer implements Runnable{

    CommonBuffer commonBuffer;

    public Producer(CommonBuffer commonBuffer) {
        this.commonBuffer = commonBuffer;
    }

    @Override
    public void run() {
       for(int i=0;i<10;i++){
           System.out.println("Producer "+Thread.currentThread().getName()+"::"+i);

           try{
               commonBuffer.produceItem(i);
               Thread.sleep(500);

           } catch (InterruptedException e) {
               throw new RuntimeException(e);
           }
       }

    }
}
