package part2_interthread_communication_and_synchronization.partB_interthreadcommunication;


public class ProducerTask implements Runnable {
  SharedResources sharedResources;

  public ProducerTask(SharedResources sharedResources) {
    this.sharedResources = sharedResources;
  }

  @Override
  public void run() {
    System.out.println("Producer Thread " + Thread.currentThread().getName());
    try{
        Thread.sleep(5000);

    } catch (InterruptedException e) {
        throw new RuntimeException(e);
    }
      sharedResources.produceItem();

  }
}
