import feedparser

FEEDS = [
    "https://news.ycombinator.com/rss",
    "https://www.electronicsweekly.com/feed/",
    "https://www.allaboutcircuits.com/rss/"
]

def get_headlines(limit: int = 5):
    headlines = []

    for url in FEEDS:
        feed = feedparser.parse(url)
        for entry in feed.entries[:limit]:
            headlines.append(entry.title)

    return headlines
