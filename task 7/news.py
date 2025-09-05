import requests

API_KEY = "929c6d79007d42418da118cbc18db39f"  # Replace with your NewsAPI key
BASE_URL = "https://newsapi.org/v2/top-headlines"

CATEGORIES = ["business", "entertainment", "general", "health", "science", "sports", "technology"]
COUNTRIES = ["us", "in", "gb", "ca", "au"]  # US, India, UK, Canada, Australia


def fetch_news(category=None, country=None):
    """Fetch news from NewsAPI"""
    params = {
        "apiKey": API_KEY,
        "category": category,
        "country": country,
        "pageSize": 10
    }
    response = requests.get(BASE_URL, params=params)
    try:
        response.raise_for_status()
    except requests.exceptions.HTTPError as e:
        print("❌ Error fetching news:", e)
        return []

    data = response.json()
    articles = data.get("articles", [])
    return articles


def show_news(articles):
    """Display news in console"""
    if not articles:
        print("⚠ No news found.")
        return
    for i, article in enumerate(articles, 1):
        print(f"\n{i}. {article.get('title')}")
        print(f"   Description: {article.get('description')}")
        print(f"   URL: {article.get('url')}")


def main():
    print("=== News Aggregator ===")

    while True:
        print("\nSelect a category:")
        for idx, cat in enumerate(CATEGORIES, 1):
            print(f"{idx}. {cat.capitalize()}")
        print("0. Exit")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("❌ Invalid input, try again.")
            continue

        if choice == 0:
            print("👋 Exiting News Aggregator...")
            break
        elif 1 <= choice <= len(CATEGORIES):
            category = CATEGORIES[choice - 1]
            print(f"\nFetching top news for category: {category}...")
            articles = fetch_news(category=category, country="us")
            show_news(articles)
        else:
            print("❌ Invalid choice, try again.")


if __name__ == "__main__":
    main()
