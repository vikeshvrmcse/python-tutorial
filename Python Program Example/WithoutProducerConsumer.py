import threading
import time

buffer = []  # Shared resource
buffer_size = 5
lock = threading.Lock()  # Optional: Remove this to completely remove synchronization

# Producer function
def producer():
    for i in range(10):
        item = f"Item {i}"
        # No locking, potential data corruption
        while len(buffer) >= buffer_size:
            pass  # Busy-waiting
        buffer.append(item)
        print(f"Produced: {item}")
        time.sleep(0.5)

# Consumer function
def consumer():
    for _ in range(10):
        while not buffer:
            pass  # Busy-waiting
        item = buffer.pop(0)  # No locking, potential data corruption
        print(f"Consumed: {item}")
        time.sleep(1)

# Create threads for producer and consumer
producer_thread = threading.Thread(target=producer)
consumer_thread = threading.Thread(target=consumer)

# Start threads
producer_thread.start()
consumer_thread.start()

# Wait for both threads to finish
producer_thread.join()
consumer_thread.join()

print("Processing complete.")
