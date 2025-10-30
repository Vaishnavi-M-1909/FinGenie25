
import requests
from bs4 import BeautifulSoup
from urllib.parse import quote_plus

HEADERS = {"User-Agent": "Mozilla/5.0"}

def search_youtube_videos(query, max_results=10, short=False):
    q = f"{query} site:youtube.com/watch"
    url = f"https://www.google.com/search?q={quote_plus(q)}"
    r = requests.get(url, headers=HEADERS, timeout=15)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")
    results = []
    for a in soup.select("a"):
        href = a.get("href", "")
        if "/url?q=" in href and "youtube.com/watch" in href:
            link = href.split("&")[0].replace("/url?q=", "")
            if "shorts" in link and not short:
                continue
            if short and "shorts" not in link:
                continue
            results.append(link)
    seen = set()
    deduped = []
    for l in results:
        if l not in seen:
            seen.add(l)
            deduped.append(l)
    return deduped[:max_results]
