from urllib.parse import urlparse
from crawl import (
    normalize_url,
    safe_get_html,
    extract_page_data , 
    get_urls_from_html
)
# the async version is in AsyncCrawler.py ,  is faster the  the sync version because it does not wait for each page to load before loading the next one
def crawl_page(base_url, current_url=None, page_data=None):
    if current_url is None : 
        current_url = base_url
    if page_data is None:
        page_data = {}
    base_url_obj = urlparse(base_url)
    current_url_obj = urlparse(current_url)
    if current_url_obj.netloc != base_url_obj.netloc:
        return page_data
    normalized_url= normalize_url(current_url)
    if normalized_url in page_data:
        return page_data
    html = safe_get_html(current_url)
    if html is None:
        return page_data
    page_data[normalized_url] = extract_page_data(html , current_url)
    next_urls = get_urls_from_html(html, base_url)
    for link in next_urls:
       page_data = crawl_page(base_url, link, page_data)
    
    return page_data
    