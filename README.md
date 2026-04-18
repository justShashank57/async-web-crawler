# Async Web Crawler

A lightweight asynchronous web crawler built with Python that fetches multiple URLs concurrently, extracts text content, and stores results in structured JSON format.

---

## 🚀 Features

* Crawl **multiple URLs concurrently** (async/await)
* Extract **clean text content** from web pages
* Save output as **JSON chunks**
* Built-in **logging**
* **Retry mechanism** for failed requests

---

## 🛠 Tech Stack

* Python 3.8+
* `asyncio`
* `aiohttp`
* `BeautifulSoup` (for parsing)
* `json`, `logging`

---

## 📂 Project Structure

```
.
├── crawler.py        # Main crawler logic
├── utils.py          # Helper functions (parsing, saving, etc.)
├── output/           # JSON output files
├── logs/             # Log files
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

```bash
git clone <your-repo-url>
cd async-web-crawler

pip install -r requirements.txt
```

---

## ▶️ Usage

```bash
python crawler.py urls.txt --concurrency 20 --retries 3
```

### Arguments

* `urls.txt` → file containing list of URLs (one per line)
* `--concurrency` → number of concurrent requests (default: 20)
* `--retries` → retry attempts for failed requests (default: 3)

---

## 🧠 How It Works

1. Reads URLs from input file
2. Uses `asyncio` + `aiohttp` to fetch pages concurrently
3. Parses HTML and extracts visible text
4. Stores results in JSON format (chunked for large data)
5. Logs successes, failures, and retries

---

## 📦 Sample Output

```json
[
  {
    "url": "https://example.com",
    "content": "Extracted text here..."
  }
]
```

---

## 🔁 Retry Logic

* Failed requests are retried up to `N` times
* Exponential backoff can be added for improvement

---

## 📊 Logging

* Logs stored in `/logs`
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
* CLI enhancements

---

## 🧪 Example URLs File

```
https://example.com
https://google.com
https://github.com
```

---

## 📌 Notes

* Avoid crawling sites that disallow bots (check `robots.txt`)
* Be mindful of rate limits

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
