package part2_interthread_communication_and_synchronization.partB_interthreadcommunication;

public class ConsumerTask implements Runnable {

  SharedResources sharedResources;

  public ConsumerTask(SharedResources sharedResources) {
    this.sharedResources = sharedResources;
  }

  @Override
  public void run() {
    System.out.println("Producer Thread " + Thread.currentThread().getName());
    sharedResources.consumeItem();
  }
}
