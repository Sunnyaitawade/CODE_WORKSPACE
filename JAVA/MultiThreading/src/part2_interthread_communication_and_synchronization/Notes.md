# **Java Multithreading – Part 2**

## **Thread Creation, Thread Lifecycle, Synchronization & Inter-Thread Communication**

Study notes | Simple English | Java examples | Interview preparation

These notes follow your uploaded *Multithreading Part 2* material (page 1), with additional simple explanations to make the concepts easier to understand and remember.&#x20;

\#30_Multhithreading Part 2.pdf



# **1. Thread Creation in Java**

There are **two main ways to create a thread** in Java.

**Thread Creation Ways**

**Runnable Interface**

implements Runnable

**Thread Class**

extends Thread

Both approaches require calling `start()` on a Thread object to start a new thread.

## **1.1 Implementing Runnable Interface**

**Meaning:** Create a class that implements the Runnable interface and override its `run()` method.

Remember:

- `Runnable` is an interface.
- It contains the `run()` method.
- `run()` contains the task that the thread should execute.
- Create a Thread object and pass the Runnable object to its constructor.
- Call `start()` to execute the task in a new thread.

**Step 1: Create a Runnable class**

```
public class MyTask implements Runnable {

    @Override
    public void run() {
        System.out.println(
            "Code executed by thread: "
            + Thread.currentThread().getName()
        );
    }
}
```

**Step 2: Start the thread**

```
public class Main {

    public static void main(String[] args) {

        System.out.println("Main thread started");

        MyTask task = new MyTask();

        Thread thread = new Thread(task);

        thread.start();

        System.out.println("Main thread finished");
    }
}
```

**Possible output:**

```
Main thread started
Main thread finished
Code executed by thread: Thread-0
```

The output order can change because both threads execute independently.

**Easy way to remember:**

`Runnable Object → Thread Object → start() → run()`

## **1.2 Extending Thread Class**

**Meaning:** Create your own class by extending the Thread class and overriding its `run()` method.

**Step 1: Create a Thread subclass**

```
public class MyThread extends Thread {

    @Override
    public void run() {
        System.out.println(
            "Code executed by thread: "
            + Thread.currentThread().getName()
        );
    }
}
```

**Step 2: Start the thread**

```
public class Main {

    public static void main(String[] args) {

        System.out.println("Main thread started");

        MyThread thread = new MyThread();

        thread.start();

        System.out.println("Main thread finished");
    }
}
```

**Possible output:**

```
Main thread started
Main thread finished
Code executed by thread: Thread-0
```

**Easy way to remember:**

`Extend Thread → Override run() → Create Object → start()`

## **1.3 Runnable vs Thread Class**

| Runnable                     | Thread                       |
| ---------------------------- | ---------------------------- |
| Implements interface         | Extends class                |
| `implements Runnable`        | `extends Thread`             |
| Implements `run()`           | Overrides `run()`            |
| Can extend another class     | Cannot extend another class  |
| Task and thread are separate | Task and thread are combined |

**Why do we have two ways?**

Java supports single inheritance for classes, but a class can implement multiple interfaces.

Example:

```
class MyTask extends Employee implements Runnable {

    @Override
    public void run() {
        System.out.println("Task running");
    }
}
```

This is possible because we are implementing Runnable while extending Employee.

Best practice

Prefer `Runnable` when you want to separate the task from the thread. It also gives your class the flexibility to extend another class.

# **2. Thread Lifecycle**

**Meaning:** Thread lifecycle describes the different states a thread passes through from creation to completion.

Remember this flow:

**NEW**

Thread object created

**RUNNABLE**

Ready or executing

**BLOCKED**

Waiting for lock

**WAITING**

Waiting for signal

**TIMED WAITING**

Waiting for time

These states can return to RUNNABLE when their conditions are satisfied.

**TERMINATED**

Thread execution completed

## **2.1 NEW**

Thread object is created, but `start()` has not been called.

```
Thread t = new Thread();

System.out.println(t.getState());
```

Output:

```
NEW
```

Remember: Object created, thread not started.

## **2.2 RUNNABLE**

Thread is ready to execute or currently executing.

```
Thread t = new Thread(() -> {
    System.out.println("Running");
});

t.start();
```

Remember: Ready for CPU or using CPU.

## **2.3 BLOCKED**

Thread is waiting to acquire a synchronized lock held by another thread.

Example:

- Thread A acquired the lock.
- Thread B wants the same lock.
- Thread B enters BLOCKED state.
- Once Thread A releases the lock, Thread B can acquire it.

Remember: Waiting for a lock.

## **2.4 WAITING**

Thread waits until another thread performs a particular action.

Common methods:

- `wait()`
- `join()`

Example:

```
synchronized (lock) {
    lock.wait();
}
```

The thread waits until another thread notifies it or it is interrupted.

Remember: Waiting without a time limit.

## **2.5 TIMED_WAITING**

Thread waits for a specific amount of time.

Common methods:

- `Thread.sleep(1000)`
- `wait(1000)`
- `join(1000)`

Example:

```
Thread.sleep(2000);
```

The thread waits for approximately 2 seconds.

Remember: Waiting with a time limit.

## **2.6 TERMINATED**

Thread execution is completed.

```
Thread t = new Thread(() -> {
    System.out.println("Task completed");
});

t.start();
```

After its `run()` method finishes, the thread becomes TERMINATED.

Remember: Thread finished. It cannot be restarted.

**Important interview point:** Java's actual `Thread.State` enum has six states. RUNNING is not a separate state; executing threads are reported as RUNNABLE.

# **3. Monitor Lock**

Before understanding synchronization, understand the Monitor Lock.

**Definition:** A monitor lock ensures that only one thread at a time can execute a synchronized section protected by the same object's lock.

Imagine a washroom with one key.

- Person A takes the key and enters.
- Person B wants to enter but must wait.
- Person A comes out and releases the key.
- Person B takes the key and enters.

The same concept applies to Java synchronization.

**Monitor Lock – Simple Example**

Thread A

Acquires lock

**Synchronized section**

Only one thread can enter using this lock

Thread B

Waits until lock is available

Example:

```
public class MonitorLockExample {

    public synchronized void task1() {

        System.out.println("Inside task1");

    }

    public void task2() {

        synchronized (this) {

            System.out.println("Inside task2");

        }
    }
}
```

Both methods use the same object's monitor lock.

If Thread A enters `task1()`, Thread B cannot enter `task2()` on the same object until the lock is released.

**Remember:** Same object + synchronized = same monitor lock.

Note: `synchronized` methods and blocks release their monitor lock when they exit, including when an exception exits the synchronized section.

# **4. Synchronization and Thread Safety**

**Problem:** What happens when multiple threads access and modify the same shared data?

Example: Two threads are trying to withdraw money from the same bank account.

Without synchronization, both threads might read the same balance and update it incorrectly.

This is called a Race Condition.

**Solution:** Use synchronization to control access to shared resources.

## **4.1 Synchronized Method**

We use the `synchronized` keyword before a method.

```
public class Counter {

    private int count = 0;

    public synchronized void increment() {
        count++;
    }

    public int getCount() {
        return count;
    }
}
```

If multiple threads call `increment()` on the same Counter object, only one thread at a time can execute that method.

## **4.2 Synchronized Block**

Instead of locking the complete method, we can lock only the required section.

```
public class Counter {

    private int count = 0;

    public void increment() {

        synchronized (this) {

            count++;

        }
    }
}
```

**Difference:**

| Synchronized Method | Synchronized Block                   |
| ------------------- | ------------------------------------ |
| Locks entire method | Locks selected code                  |
| Less control        | More control                         |
| Simple to implement | Useful for smaller critical sections |

**Interview tip:** Use synchronization only where shared mutable data needs protection. Avoid unnecessary locking because it can reduce performance.

# **5. Inter-Thread Communication**

**Definition:** Inter-thread communication allows multiple threads to coordinate with each other while working on a shared resource.

Instead of continuously checking whether a task is completed, a thread can wait until another thread signals it.

Java provides three important methods:

| Method        | Meaning                                    |
| ------------- | ------------------------------------------ |
| `wait()`      | Thread waits and releases the monitor lock |
| `notify()`    | Wakes up one waiting thread                |
| `notifyAll()` | Wakes up all waiting threads               |

These methods belong to the `Object` class, not the Thread class.

## **5.1 wait()**

- Makes the current thread wait.
- Releases the monitor lock of that object.
- Must be called while holding that object's monitor lock.
- The thread needs to reacquire the lock before continuing.

```
synchronized (lock) {

    lock.wait();

}
```

## **5.2 notify()**

- Wakes up one thread waiting on the same object's monitor.
- Does not immediately release the lock.
- The awakened thread continues only after acquiring the lock.

```
synchronized (lock) {

    lock.notify();

}
```

## **5.3 notifyAll()**

- Wakes all threads waiting on the same object's monitor.
- Only one can acquire the lock at a time.
- Other threads continue waiting until they get the lock.

```
synchronized (lock) {

    lock.notifyAll();

}
```

**Easy way to remember:**

- `wait()` = Sleep and release lock.
- `notify()` = Wake one.
- `notifyAll()` = Wake everyone.

### **Important differences**

| wait()                     | sleep()                        |
| -------------------------- | ------------------------------ |
| Object class method        | Thread class method            |
| Releases monitor lock      | Does not release monitor lock  |
| Used for coordination      | Used for time-based pause      |
| Must hold object's monitor | No synchronized block required |

# **6. Producer-Consumer Problem**

This is one of the most important practical examples of multithreading.

**Definition:** Producer creates data and Consumer consumes data. Both share a common resource.

Imagine a food delivery application:

- Producer = Restaurant preparing food.
- Shared Buffer = Food storage area.
- Consumer = Delivery person collecting food.

Rules:

1. Producer should not produce when the buffer is full.
2. Consumer should not consume when the buffer is empty.
3. Both must coordinate with each other.

**Producer-Consumer Flow**

**Producer Thread**

Creates data

**Shared Buffer**

Has space

Producer can add

Empty

Consumer waits

**Consumer Thread**

Consumes data

## **6.1 Basic Producer-Consumer Example from your notes**

Your material demonstrates a shared resource using a boolean variable.

- `itemAvailable = false` means no item is available.
- Producer adds an item and changes it to `true`.
- Consumer waits until an item is available.
- Consumer consumes it and changes it back to `false`.

### **SharedResource.java**

```
public class SharedResource {

    boolean itemAvailable = false;

    public synchronized void addItem() {

        itemAvailable = true;

        System.out.println(
            "Item added by: "
            + Thread.currentThread().getName()
        );

        notifyAll();
    }

    public synchronized void consumeItem() {

        System.out.println(
            "Consumer invoked by: "
            + Thread.currentThread().getName()
        );

        while (!itemAvailable) {

            try {
                wait();
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
                return;
            }
        }

        System.out.println(
            "Item consumed by: "
            + Thread.currentThread().getName()
        );

        itemAvailable = false;
    }
}
```

### **ProducerTask.java**

```
public class ProducerTask implements Runnable {

    SharedResource resource;

    public ProducerTask(SharedResource resource) {
        this.resource = resource;
    }

    @Override
    public void run() {

        System.out.println("Producer thread started");

        try {
            Thread.sleep(1000);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
            return;
        }

        resource.addItem();
    }
}
```

### **ConsumerTask.java**

```
public class ConsumerTask implements Runnable {

    SharedResource resource;

    public ConsumerTask(SharedResource resource) {
        this.resource = resource;
    }

    @Override
    public void run() {

        System.out.println("Consumer thread started");

        resource.consumeItem();
    }
}
```

### **Main.java**

```
public class Main {

    public static void main(String[] args) {

        SharedResource resource = new SharedResource();

        Thread producer = new Thread(
            new ProducerTask(resource)
        );

        Thread consumer = new Thread(
            new ConsumerTask(resource)
        );

        producer.start();
        consumer.start();
    }
}
```

**Possible execution flow:**

```
Consumer thread started
Producer thread started
Consumer invoked
Consumer waits
Producer adds item
Producer calls notifyAll()
Consumer wakes up
Consumer consumes item
```

The exact output order may vary.

## **6.2 Understand the code step by step**

| Step | What happens?                         |
| ---- | ------------------------------------- |
| 1    | Create SharedResource object          |
| 2    | Create Producer thread                |
| 3    | Create Consumer thread                |
| 4    | Consumer checks itemAvailable         |
| 5    | If false, consumer calls wait()       |
| 6    | Producer adds item                    |
| 7    | Producer calls notifyAll()            |
| 8    | Consumer wakes up and reacquires lock |
| 9    | Consumer consumes item                |

**Why use while instead of if?**

```
while (!itemAvailable) {
    wait();
}
```

Because after waking up, the condition must be checked again.

A notification does not guarantee that the condition is still true. This also protects against spurious wakeups.

# **7. Producer-Consumer Assignment**

Practice yourself

Your uploaded notes finish with this assignment.

**Question:**

Two threads, Producer and Consumer, share a common fixed-size buffer as a queue.

- Producer generates data and puts it into the buffer.
- Consumer takes data from the buffer.
- Producer must not produce data if the buffer is full.
- Consumer must not consume data if the buffer is empty.

**Your task:**

Implement this problem using:

1. `Runnable` interface.
2. `synchronized` methods or blocks.
3. `wait()`.
4. `notifyAll()`.
5. A fixed-size queue or buffer.

**Hint:** Use `Queue<Integer>` and `LinkedList<Integer>` for the shared buffer.

# **8. Quick Revision – Remember These Points**

| Concept         | One-line explanation                 |
| --------------- | ------------------------------------ |
| Runnable        | Defines the task to execute          |
| Thread          | Executes the task independently      |
| start()         | Starts a new thread                  |
| run()           | Contains thread execution logic      |
| NEW             | Thread object created                |
| RUNNABLE        | Ready or executing                   |
| BLOCKED         | Waiting for monitor lock             |
| WAITING         | Waiting indefinitely                 |
| TIMED_WAITING   | Waiting for specified time           |
| TERMINATED      | Execution completed                  |
| Monitor Lock    | Controls access to synchronized code |
| Synchronization | Protects shared data                 |
| wait()          | Waits and releases monitor lock      |
| notify()        | Wakes one waiting thread             |
| notifyAll()     | Wakes all waiting threads            |
| Producer        | Creates data                         |
| Consumer        | Uses data                            |
| Race Condition  | Result depends on thread timing      |

# **9. Important Java Multithreading Interview Questions**

Try answering these without looking at the notes.

**Test your understanding**

6/11 answers viewed

**1. What are the two ways to create a thread in Java?**

ANSWER

Implement Runnable interface or extend Thread class.

**2. Why is Runnable generally preferred over extending Thread?**

ANSWER

It separates the task from the thread and allows the class to extend another class.

**3. What is the difference between start() and run()?**

ANSWER

start() starts a new thread. Calling run() directly executes it like a normal method on the current thread.

**4. How many official thread states are there in Java?**

ANSWER

Six: NEW, RUNNABLE, BLOCKED, WAITING, TIMED_WAITING and TERMINATED.

**5. What is a Monitor Lock?**

ANSWER

An object's lock used to ensure that only one thread at a time enters synchronized code protected by that lock.

**6. What is synchronization?**

ANSWER

A mechanism to control concurrent access to shared resources.

**7. What is the difference between wait() and sleep()?**

Show answer

**8. Why must wait() be called inside synchronized code?**

Show answer

**9. What is the difference between notify() and notifyAll()?**

Show answer

**10. Why do we use while instead of if with wait()?**

Show answer

**11. What is the Producer-Consumer problem?**

Show answer

Reset answers

## **Final memory trick**

**Remember the complete Part 2 flow:**

1. Create a thread → Runnable / Thread.
2. Understand its life → Thread Lifecycle.
3. Protect shared data → Synchronization.
4. Control access → Monitor Lock.
5. Coordinate threads → wait / notify / notifyAll.
6. Apply everything → Producer-Consumer Problem.

# **Create → Execute → Protect → Communicate**

**My recommendation:** First understand Runnable vs Thread, then thread lifecycle, then Monitor Lock and synchronization. Finally, spend the most practice time on Producer-Consumer because it connects almost all the concepts in this lesson.