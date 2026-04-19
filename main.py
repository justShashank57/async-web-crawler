import asyncio
import aiohttp

from fetcher import async_fetch
from parser import extract_text
from saver import save_json
from logger import Logger

logger = Logger()

urls = [
    "https://example.com",
    "https://httpbin.org/html",
    "https://jsonplaceholder.typicode.com/posts/1",
    "https://httpbin.org/delay/2",
    "https://httpbin.org/status/500",
    "https://careers.entnt.in/",
    "https://www.entnt.in/"
]

async def process_url(session, url):
      html = await async_fetch(session, url, logger)

      if not html:
         logger.error(f"skipping {url}")
         return
      
      text = extract_text(html)

      save_json(url, text)
      logger.info(f"Saved {url}")


async def main():
    async with aiohttp.ClientSession() as session:
          tasks = [process_url(session, url) for url in urls]
          await asyncio.gather(*tasks)

    logger.info("Crawling completed")



if __name__ == "__main__":
    asyncio.run(main())