"""
競合サイトの商品情報を定期収集してCSVに蓄積する。

デモ対象: books.toscrape.com (スクレイピング練習用の公開サイト)
本番案件では発注者の競合サイトに合わせてセレクタを調整する。
"""
from datetime import datetime
from pathlib import Path
import csv
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://books.toscrape.com/"
OUTPUT_FILE = Path(__file__).parent / "output" / "books.csv"
TIMEOUT_SEC = 10
USER_AGENT = "PortfolioSampleScraper/1.0 (educational use)"


def fetch_page(url: str) -> BeautifulSoup:
    res = requests.get(url, timeout=TIMEOUT_SEC, headers={"User-Agent": USER_AGENT})
    res.raise_for_status()
    res.encoding = res.apparent_encoding
    return BeautifulSoup(res.text, "html.parser")


def parse_books(soup: BeautifulSoup) -> list[dict]:
    books = []
    for article in soup.select("article.product_pod"):
        title = article.h3.a["title"]
        price = article.select_one("p.price_color").text.strip()
        availability = article.select_one("p.instock.availability").text.strip()
        rating_classes = article.select_one("p.star-rating")["class"]
        rating = next((c for c in rating_classes if c != "star-rating"), "Unknown")
        books.append({
            "title": title,
            "price": price,
            "availability": availability,
            "rating": rating,
        })
    return books


def append_csv(rows: list[dict], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    file_exists = path.exists()
    fetched_at = datetime.now().isoformat(timespec="seconds")
    fieldnames = ["fetched_at", "title", "price", "availability", "rating"]
    with path.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        if not file_exists:
            writer.writeheader()
        for row in rows:
            writer.writerow({"fetched_at": fetched_at, **row})


def main() -> None:
    print(f"取得開始: {BASE_URL}")
    soup = fetch_page(BASE_URL)
    books = parse_books(soup)
    append_csv(books, OUTPUT_FILE)
    print(f"取得完了: {len(books)}件 → {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
