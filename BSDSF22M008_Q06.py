from multiprocessing import Pool, Queue, Process
import requests
from bs4 import BeautifulSoup

def fetch_and_count(url):
    try:
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")
        text = soup.get_text()
        words = text.split()
        title = soup.title.string if soup.title else url
        return {title: len(words)}
    except Exception as e:
        return {url: f"Error: {e}"}


def postgres_worker(queue):
    while True:
        item = queue.get()
        if item is None:  
            break
        print(f"Inserting into Postgres (simulated): {item}", flush = True)


if __name__ == "__main__":
    urls = [
        "https://en.wikipedia.org/wiki/Python_(programming_language)",
        "https://en.wikipedia.org/wiki/Artificial_intelligence",
        "https://en.wikipedia.org/wiki/Machine_learning",
    ]

    q = Queue()

    worker = Process(target=postgres_worker, args=(q,))
    worker.start()

    with Pool(processes=3) as pool:
        results = pool.map(fetch_and_count, urls)

    for r in results:
        q.put(r)

    q.put(None)
    worker.join()

    print("\nFinal Results:")
    for r in results:
        print(r)
