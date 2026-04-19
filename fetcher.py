import aiohttp
import asyncio

async def async_fetch(session, url, logger, retries=3):
        for attempt in range(3):  # Retry up to 3 times
            try:
                async with session.get(url) as response:
                    if response.status >= 500:
                        raise Exception(f"Server error: {response.status}")
                    text = await response.text()
                    logger.info(f"Fetched {url}")
                    return text
            except Exception as e:
                logger.error(f"{url} failed attempt {attempt+1}: {e}")
                if attempt == retries - 1:
                    print(f"Final failure for {url}: {e}")
                    return None
                await asyncio.sleep(2 ** attempt)  # Wait before retrying