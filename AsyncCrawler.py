import asyncio
import aiohttp
from crawl import extract_page_data ,get_urls_from_html
from urllib.parse import urlparse
class AsyncCrawler : 
    def __init__(self, base_url, max_pages ,  max_concurrency):
        self.base_url = base_url
        self.base_domain = urlparse(base_url).netloc
        self.page_data = {}
        self.lock = asyncio.Lock()        
        self.session = None
        self.max_pages = max_pages
        self.max_concurrency = max_concurrency
        self.semaphore = asyncio.Semaphore(self.max_concurrency)
        self.should_stop = False
        self.all_tasks = set()
    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.session.close()

    async def add_page_visit(self, normalized_url):
        async with self.lock:
            if self.should_stop:
                return False
            if normalized_url in self.page_data:
                return False
            if len(self.page_data) >= self.max_pages:
                self.should_stop = True
                print("Reached maximum number of pages to crawl.")
                for task in self.all_tasks:
                    if not task.done():
                        task.cancel()
                return False
            return True
       
    async def get_html(self, url):
        try:
            async with self.session.get(
                url, headers={"User-Agent": "BootCrawler/1.0"}
            ) as response:
                if response.status > 399:
                    print(f"Error: HTTP {response.status} for {url}")
                    return None

                content_type = response.headers.get("content-type", "")
                if "text/html" not in content_type:
                    print(f"Error: Non-HTML content {content_type} for {url}")
                    return None

                return await response.text()
        except Exception as e:
            print(f"Error fetching {url}: {e}")
            return None
    
    async def crawl_page(self, current_url=None):
        if self.should_stop:
            return
        current_url_obj = urlparse(current_url)
        if current_url_obj.netloc != self.base_domain:
            return
        if current_url is None:
            current_url = self.base_url
        # Call and await add_page_visit; return early if not a new page
        is_new = await self.add_page_visit(current_url)
        if not is_new:
            return
        async with self.semaphore:
            print(
                f"Crawling {current_url} (Active: {self.max_concurrency - self.semaphore._value})"
            )
            # Fetch the page's HTML
            html = await self.get_html(current_url)
            if html is None:
                return

            # Extract page data
            data = extract_page_data(html, current_url)

            # Safely add page data to the dictionary
            async with self.lock:
                self.page_data[current_url] = data

            # Extract new URLs from the page data (assuming data contains 'urls' key)
            next_urls = get_urls_from_html(html, self.base_url)
            if self.should_stop:
                return
            # Wait for all tasks to complete
            tasks = []
        for next_url in next_urls:
            task = asyncio.create_task(self.crawl_page(next_url))
            tasks.append(task)
            self.all_tasks.add(task)

        if tasks:
            try:
                await asyncio.gather(*tasks, return_exceptions=True)
            finally:
                for task in tasks:
                    self.all_tasks.discard(task)

           
    async def crawl(self):
        await self.crawl_page(self.base_url)
        return self.page_data
async def crawl_site_async(base_url  ,max_pages, max_concurrency):
        async with AsyncCrawler(base_url , max_pages , max_concurrency ) as crawler:
            return await crawler.crawl()
        return self.page_data
