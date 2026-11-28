package part2_interthread_communication_and_synchronization.Assignment;

import part2_interthread_communication_and_synchronization.partB_interthreadcommunication.SharedResources;

public class Consumer implements Runnable {
    CommonBuffer commonBuffer;

    public Consumer(CommonBuffer commonBuffer) {
        this.commonBuffer = commonBuffer;
    }

    @Override
    public void run() {

        for(int i=0;i<10;i++){
            try {

                int consumedItem = commonBuffer.consumeItem();

                System.out.println(Thread.currentThread().getName()+" consumedItem:"+consumedItem);

                Thread.sleep(1000);

            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
                return;
            }

        }
    }
}
