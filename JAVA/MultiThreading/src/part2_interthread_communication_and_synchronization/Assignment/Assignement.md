Question:

Two threads, Producer and Consumer, share a common fixed-size buffer as a queue.
- Producer generates data and puts it into the buffer.
- Consumer takes data from the buffer.
- Producer must not produce data if the buffer is full.
- Consumer must not consume data if the buffer is empty.
  Hint: Use Queue<Integer> and LinkedList<Integer> for the shared buffer.