
# Async Web Crawler

A lightweight asynchronous web crawler built with Python that fetches multiple URLs concurrently, extracts and cleans text content, and stores results in structured JSON format. Includes logging and retry logic.

---


## 🚀 Features

* Crawl **multiple URLs concurrently** using `asyncio` and `aiohttp`
* Extract and clean **text content** from web pages
* Save output as **JSON** files (one per URL)
* Built-in **logging** to file and console
* **Retry mechanism** for failed requests

---


## 🛠 Tech Stack

* Python 3.8+
* `asyncio`, `aiohttp`
* `re` (for parsing/cleaning text)
* `json`, `os`, `datetime`, `logging`

---


## 📂 Project Structure

```
.
├── main.py        # Entry point, orchestrates crawling
├── fetcher.py     # Async fetch logic with retries
├── parser.py      # HTML/text extraction and cleaning
├── saver.py       # Save results as JSON
├── logger.py      # Simple logger class
├── data/          # JSON output files (per-URL)
├── logs/          # Log files
└── README.md
```

---


## ⚙️ Installation

```bash
git clone <your-repo-url>
cd CRAWLER
# (Optional) Create a virtual environment
# python -m venv venv && venv\Scripts\activate
pip install aiohttp
```

---


## ▶️ Usage

Edit the list of URLs in `main.py` (the `urls` variable).

Run the crawler:

```bash
python main.py
```

---


## 🧠 How It Works

1. Reads URLs from the `urls` list in `main.py`
2. Uses `asyncio` + `aiohttp` to fetch pages concurrently
3. Parses HTML and extracts/cleans visible text
4. Stores results in JSON format (one file per URL in `data/`)
5. Logs successes, failures, and retries to `logs/crawler.log`

---


## 📦 Sample Output

Each file in `data/` contains:

```json
{
  "url": "https://example.com",
  "content": "Extracted text here...",
  "timestamp": "2026-04-19T12:34:56.789123"
}
```

---


## 🔁 Retry Logic

* Failed requests are retried up to 3 times (with exponential backoff)

---


## 📊 Logging

* Logs stored in `logs/crawler.log`
* Includes:
  * Request status
  * Errors
  * Retry attempts

---


## 💡 Future Improvements

* Add rate limiting
* Add proxy support
* Improve text cleaning (remove boilerplate)
* Add database storage (MongoDB / PostgreSQL)
* CLI enhancements (argument parsing, input file)

---


## 🧪 Example URLs List

Edit the `urls` list in `main.py`:

```
urls = [
  "https://example.com",
  "https://httpbin.org/html",
  ...
]
```

---


## 📌 Notes

* Avoid crawling sites that disallow bots (check `robots.txt`)
* Be mindful of rate limits and site terms

---


## 🏁 Summary

This project demonstrates:

* Async programming in Python
* Real-world API/network handling
* Fault tolerance (retries + logging)
* Data processing and storage

---


## 📄 License

MIT License
