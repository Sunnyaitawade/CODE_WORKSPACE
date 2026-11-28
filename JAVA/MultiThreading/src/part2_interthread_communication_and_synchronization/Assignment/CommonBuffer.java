package part2_interthread_communication_and_synchronization.Assignment;

import java.util.LinkedList;
import java.util.Queue;

public class CommonBuffer {

    private final Queue<Integer> queue = new LinkedList<>();
    private final int capacity = 5;

    //Each object of class is one monitorLock:: 1 object = 1 Monitor Lock
    //To add monitor lock we need to use synchronized on method or block
    public synchronized void produceItem(int item) {

        while (queue.size() == capacity) {
            try {
                wait();//it releases all monitor lock
            } catch (InterruptedException e) {
                e.printStackTrace();
            }
        }
        queue.add(item);
        notify();
    }

    public synchronized int consumeItem() {

        while (queue.size() == 0) {
            try {
                wait();//it releases all monitor lock
            } catch (InterruptedException e) {
                e.printStackTrace();
            }
        }
        int item = queue.poll();
        notify();
        return item;
    }
}
