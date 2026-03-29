import threading
import queue
import time

# Shared queue for producer-consumer
buffer = queue.Queue(maxsize=5)

# Producer function
def producer():
    for i in range(10):
        item = f"Item {i}"
        buffer.put(item)
        print(f"Produced: {item}")
        time.sleep(0.5)

# Consumer function
def consumer():
    while True:
        item = buffer.get()
        if item is None:  # Sentinel to exit
            break
        print(f"Consumed: {item}")
        time.sleep(1)

# Create threads for producer and consumer
producer_thread = threading.Thread(target=producer)
consumer_thread = threading.Thread(target=consumer)

# Start threads
producer_thread.start()
consumer_thread.start()

# Wait for producer to finish
producer_thread.join()

# Signal consumer to exit
buffer.put(None)

# Wait for consumer to finish
consumer_thread.join()

print("Processing complete.")
