from multiprocessing import Process, Queue
import time
import random

def producer(q, tasks):
    print("Producer started — sending tasks...")
    for task in tasks:
        print(f"Producing task: {task}")
        q.put(task)
        time.sleep(0.5)
    
    for _ in range(3):  
        q.put(None)
    print("Producer finished sending tasks.\n")


def worker(q, worker_id):
    while True:
        task = q.get()
        if task is None:
            break
        print(f"Worker {worker_id} executing: {task}")
        time.sleep(random.uniform(0.5, 1.5))
        print(f"Worker {worker_id} finished: {task}")
    print(f"Worker {worker_id} exiting.")


if __name__ == "__main__":
    
    q = Queue()

    
    tasks = [
        "SELECT * FROM users WHERE age > 25;",
        "INSERT INTO logs VALUES ('login', NOW());",
        "UPDATE orders SET status='shipped' WHERE id=101;",
        "DELETE FROM temp_data WHERE date < '2024-01-01';",
        "SELECT COUNT(*) FROM transactions;",
    ]

    p = Process(target=producer, args=(q, tasks))
    p.start()

    workers = []
    for i in range(3):
        w = Process(target=worker, args=(q, i+1))
        w.start()
        workers.append(w)

    p.join()
    for w in workers:
        w.join()

    print("\nAll tasks processed successfully.")
