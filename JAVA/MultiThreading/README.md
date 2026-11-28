# Core Java – Multithreading & Concurrency

A comprehensive hands-on Java learning repository covering Multithreading, Thread Synchronization, Inter-Thread Communication, Executor Framework, Concurrency Utilities, Concurrent Collections, Locks, Atomic Variables, and Advanced Concurrency Concepts.

## 📌 Project Overview

This project is designed to build a strong understanding of Java Multithreading and Concurrency through theoretical concepts, practical examples, real-world scenarios, and interview-oriented programs.

**Objectives:**
- Understand Java thread architecture and lifecycle.
- Learn thread creation and execution.
- Understand synchronization and thread safety.
- Implement inter-thread communication.
- Work with Executor Framework and thread pools.
- Explore Java concurrency utilities.
- Understand concurrent collections and atomic variables.
- Implement locks, semaphores, and parallel processing.
- Identify and resolve concurrency problems.
- Apply multithreading best practices in real-world applications.

## 🛠️ Technologies Used

| Technology | Details |
|---|---|
| Language | Java |
| IDE | IntelliJ IDEA |
| Core API | java.lang |
| Concurrency API | java.util.concurrent |
| Collections | java.util.concurrent collections |
| Java Version | Java 17+ recommended |
| Build Tool | Maven (optional) |

## 📚 Learning Roadmap

### Part 1 – Introduction & Thread Basics

- Introduction to Multithreading
- Definition of Multithreading
- Benefits and Challenges
- Processes vs Threads
- Multithreading in Java
- Java Memory Model of Process and Thread
- Creating Threads
- Extending Thread Class
- Implementing Runnable Interface
- Thread Lifecycle:
    - NEW
    - RUNNABLE
    - BLOCKED
    - WAITING
    - TIMED_WAITING
    - TERMINATED

### Part 2 – Inter-Thread Communication & Synchronization

- Synchronization and Thread Safety
- Synchronized Methods
- Synchronized Blocks
- Inter-Thread Communication
- wait(), notify(), notifyAll()
- Producer-Consumer Problem (Assignment)

### Part 3 – Advanced Thread Concepts

- Producer-Consumer Problem (Solution)
- Deprecated Thread Methods:
    - stop()
    - suspend()
    - resume()
- Thread Joining
- Volatile Keyword
- Thread Priority
- Daemon Threads

### Part 4 – Executor Framework

- Thread Pools
- Executor Framework
- ThreadPoolExecutor
- Callable and Future
- Fork/Join Framework
- ThreadLocal

### Part 5 – Concurrency Utilities

- java.util.concurrent Package
- Executors and ExecutorService
- Callable and Future
- CompletableFuture
- ScheduledExecutorService
- CountDownLatch
- CyclicBarrier
- Phaser
- Exchanger

### Part 6 – Concurrent Collections

- ConcurrentHashMap
- ConcurrentLinkedQueue
- ConcurrentLinkedDeque
- CopyOnWriteArrayList
- BlockingQueue Interface
- ArrayBlockingQueue
- LinkedBlockingQueue
- PriorityBlockingQueue

### Part 7 – Atomic Variables

- AtomicInteger
- AtomicLong
- AtomicBoolean
- AtomicReference
- AtomicReferenceArray
- Compare-and-Swap (CAS) Operations

### Part 8 – Locks and Semaphores

- ReentrantLock
- ReadWriteLock
- StampedLock
- Semaphores
- Lock Interface
- Condition Interface

### Part 9 – Parallel Streams

- Sequential vs Parallel Streams
- Parallel Stream Execution
- Common ForkJoinPool
- Performance Considerations
- Parallel Stream Examples

### Part 10 – Best Practices and Design Patterns

- Thread Safety Best Practices
- Immutable Objects
- ThreadLocal Usage
- Double-Checked Locking and Its Issues
- Concurrency Design Patterns

### Part 11 – Common Concurrency Issues

- Deadlocks
- Starvation
- Livelocks
- Race Conditions
- Strategies for Avoiding Concurrency Issues

### Part 12 – Java Version Features

**Java 9+**
- Reactive Programming with Flow API
- CompletableFuture Enhancements
- Process API Updates

**Java 11+**
- Local Variable Type Inference (var)
- Enhancements in Optional
- New String Methods

Note: Some Java 11+ topics are general Java language/library features rather than concurrency-specific topics.

## 📂 Project Structure

```text
Core-Java-Multithreading
│
└── src
    └── main
        └── java
            └── com.java.multithreading
                │
                ├── part1
                ├── part2
                ├── part3
                ├── part4
                ├── part5
                ├── part6
                ├── part7
                ├── part8
                ├── part9
                ├── part10
                ├── part11
                └── part12
```

Each part contains individual packages for specific concepts and separate Java classes for practical demonstrations.

## 💻 How to Run

1. Clone or download this repository.
2. Open the project in IntelliJ IDEA.
3. Configure JDK 17 or above.
4. Navigate to the required package.
5. Open the example Java class.
6. Right-click and select **Run**.

Example:

```java
public class ThreadDemo {

    public static void main(String[] args) {

        Thread thread = new Thread(() -> {
            System.out.println(
                "Thread is running: " +
                Thread.currentThread().getName()
            );
        });

        thread.start();
    }
}
```

## 🎯 Practical Assignments

| Assignment | Concepts |
|---|---|
| Create threads using Thread and Runnable | Thread creation |
| Implement synchronized counter | Synchronization |
| Implement Producer-Consumer | wait/notify |
| Demonstrate race condition | Thread safety |
| Implement ExecutorService | Thread pools |
| Implement Callable and Future | Asynchronous execution |
| Implement CompletableFuture | Async programming |
| Implement deadlock example | Concurrency issues |
| Implement thread-safe collections | Concurrent collections |
| Implement banking transaction simulation | Locks and synchronization |

## 🎓 Learning Outcomes

After completing this repository, you should be able to:

- Write multithreaded Java applications.
- Understand JVM thread execution and synchronization.
- Build thread-safe applications.
- Handle concurrent tasks efficiently.
- Use ExecutorService and CompletableFuture.
- Select suitable concurrent collections.
- Debug race conditions and deadlocks.
- Apply concurrency concepts in Spring Boot and microservices.

## 📖 Recommended Learning Approach

1. Understand the theory.
2. Write a basic Java example.
3. Execute and observe the output.
4. Experiment with multiple threads.
5. Understand internal execution.
6. Implement a real-world scenario.
7. Practice interview questions.

---

**Author:** Sunny

**Repository:** Core Java – Multithreading & Concurrency

**Purpose:** Java Learning | Hands-on Practice | Interview Preparation | Real-world Development