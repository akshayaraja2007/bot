import feedparser
from datetime import datetime

SOURCES = {
    "Top News": "https://news.google.com/rss",
    "Technology": "https://news.google.com/rss/search?q=technology",
    "Business": "https://news.google.com/rss/search?q=business",
    "Science": "https://news.google.com/rss/search?q=science",
    "Electronics": "https://news.google.com/rss/search?q=electronics"
}

def get_today_news(category, limit=15):
    feed = feedparser.parse(SOURCES[category])
    today = datetime.utcnow().date()
    items = []

    for entry in feed.entries:
        if hasattr(entry, "published_parsed"):
            pub_date = datetime(*entry.published_parsed[:6]).date()
            if pub_date == today:
                items.append({
                    "title": entry.title,
                    "link": entry.link
                })
        if len(items) >= limit:
            break

    return items
