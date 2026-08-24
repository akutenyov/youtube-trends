"""Collect YouTube trending videos and export them to Excel."""

import os
from datetime import datetime
from pathlib import Path

from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from openpyxl import Workbook


COUNTRIES = {
    "Україна": "UA",
    "Німеччина": "DE",
    "США": "US",
    "Велика Британія": "GB",
}
TOP_N = 10
OUTPUT_DIR = Path(__file__).parent / "output"
HEADERS = ["Країна", "Назва відео", "Дата публікації", "Перегляди", "Посилання"]


def fetch_videos(youtube, region_code: str) -> list[dict]:
    """Return popular videos for one country, or an empty list on API error."""
    try:
        response = youtube.videos().list(
            part="snippet,statistics",
            chart="mostPopular",
            regionCode=region_code,
            maxResults=TOP_N,
        ).execute()
        return response.get("items", [])
    except HttpError as error:
        print(f"Помилка YouTube API для {region_code}: {error}")
        return []


def video_row(country: str, video: dict) -> list[str]:
    """Convert an API video item into one Excel row."""
    snippet = video.get("snippet", {})
    statistics = video.get("statistics", {})
    video_id = video.get("id", "")

    return [
        country,
        snippet.get("title", "Невідома назва"),
        snippet.get("publishedAt", "")[:10] or "Невідомо",
        statistics.get("viewCount", "Невідомо"),
        f"https://www.youtube.com/watch?v={video_id}",
    ]


def main() -> None:
    if not 1 <= TOP_N <= 50:
        raise SystemExit("TOP_N має бути числом від 1 до 50.")

    api_key = os.getenv("YOUTUBE_API_KEY")
    if not api_key:
        raise SystemExit('Не задано YOUTUBE_API_KEY. Виконайте: $env:YOUTUBE_API_KEY = "ваш_ключ"')

    youtube = build("youtube", "v3", developerKey=api_key, cache_discovery=False)
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "YouTube Trends"
    sheet.append(HEADERS)

    for country, region_code in COUNTRIES.items():
        videos = fetch_videos(youtube, region_code)
        print(f"\n{country}: знайдено {len(videos)} відео")

        for number, video in enumerate(videos, start=1):
            row = video_row(country, video)
            sheet.append(row)
            print(f"{number}. {row[1]} — {row[3]} переглядів")

    OUTPUT_DIR.mkdir(exist_ok=True)
    filename = f"youtube_trends_{datetime.now():%Y-%m-%d_%H-%M-%S}.xlsx"
    filepath = OUTPUT_DIR / filename
    workbook.save(filepath)
    print(f"\nExcel-звіт збережено: {filepath}")


if __name__ == "__main__":
    main()
