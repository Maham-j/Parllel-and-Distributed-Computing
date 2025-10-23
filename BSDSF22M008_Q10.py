
from multiprocessing import Pool
import threading
import requests
from bs4 import BeautifulSoup
import yaml
import os

def fetch_article(url):
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=headers, timeout=5)
        if response.status_code != 200:
            return {"title": str(url), "summary": f"Error: HTTP {response.status_code}"}

        soup = BeautifulSoup(response.text, "html.parser")
        title = str(soup.title.string) if soup.title else str(url)
        paragraphs = [p.get_text() for p in soup.find_all("p")]
        summary = " ".join(paragraphs[:2]) or "No content available"
        return {"title": title, "summary": summary}

    except Exception as e:
        return {"title": str(url), "summary": f"Error: {e}"}

def write_yaml(data, directory="articles_yaml"):
    os.makedirs(directory, exist_ok=True)
    safe_name = data['title'][:40].replace(" ", "_").replace("/", "_")
    filepath = os.path.join(directory, f"{safe_name}.yaml")

    clean_data = {k: str(v) for k, v in data.items()}

    with open(filepath, "w", encoding="utf-8") as f:
        yaml.dump(clean_data, f, allow_unicode=True)

    print(f"[Thread] Wrote: {filepath}", flush=True)

def process_article(url):
    article_data = fetch_article(url)
    t = threading.Thread(target=write_yaml, args=(article_data,))
    t.start()
    t.join(timeout=10)
    return article_data["title"]

if __name__ == "__main__":
    urls = [
        "https://en.wikipedia.org/wiki/Python_(programming_language)",
        "https://en.wikipedia.org/wiki/Artificial_intelligence",
        "https://en.wikipedia.org/wiki/Machine_learning",
    ]

    print("⏳ Starting hybrid parallel processing...\n", flush=True)
    with Pool(processes=3) as pool:
        titles = pool.map(process_article, urls)

    print("\n✅ Completed successfully:")
    for title in titles:
        print("-", title)
