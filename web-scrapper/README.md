# Web Scraper

Простой веб-скрейпер на Python, который собирает заголовки 10 статей с сайта [Hacker News](https://news.ycombinator.com/) с помощью `requests` и `BeautifulSoup` и сохраняет их в CSV-файл.

## Возможности

- Получение HTML-страницы с помощью `requests`.
- Парсинг HTML через `BeautifulSoup`.
- Извлечение заголовков статей.
- Ограничение количества заголовков до 10.
- Сохранение результатов в CSV.

## Установка

Для работы необходим Python 3.12+ и [uv](https://docs.astral.sh/uv/).

Клонируйте репозиторий:

```bash
git clone https://github.com/Luces0/python-and-tools-practice.git
cd python-and-tools-practice/web-scraper
```

Установите зависимости:

```bash
uv sync
```

## Использование

Запустите программу:

```bash
uv run python main.py
```

Программа получает заголовки статей с [Hacker News](https://news.ycombinator.com/) и сохраняет их в файл `titles.csv` в директории проекта.

## Технологии

- Python 3
- uv
- Requests
- BeautifulSoup4
- CSV
- Pathlib
