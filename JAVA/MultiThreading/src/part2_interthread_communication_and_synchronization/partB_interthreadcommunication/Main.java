package part2_interthread_communication_and_synchronization.partB_interthreadcommunication;

public class Main {
    public static void main(String[] args){

        System.out.println("Main Start");
        SharedResources sharedResources = new SharedResources();
        ProducerTask producerTask = new ProducerTask(sharedResources);
        ConsumerTask consumerTask = new ConsumerTask(sharedResources);

        //Thread state:: NEW
        Thread producerThread = new Thread(producerTask);
        Thread consumerThread = new Thread(consumerTask);

        //Thread state:: RUNNABLE
        producerThread.start();
        consumerThread.start();
        System.out.println("Main End");

    }
}
