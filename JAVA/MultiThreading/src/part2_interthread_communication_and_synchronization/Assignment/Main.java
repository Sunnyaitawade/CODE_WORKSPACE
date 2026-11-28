package part2_interthread_communication_and_synchronization.Assignment;

public class Main {
    public static void main(String[] args){
        CommonBuffer commonBuffer = new CommonBuffer();

        //THREAD STATE:: NEW
        Thread producerThread = new Thread(new Producer(commonBuffer));
        Thread consumerThread = new Thread(new Consumer(commonBuffer));

        //THREAD STATE:: READY
        producerThread.start();
        consumerThread.start();
    }
}
