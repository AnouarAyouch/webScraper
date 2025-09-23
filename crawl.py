import requests 
from bs4 import BeautifulSoup
from urllib.parse import urlparse
def normalize_url(url: str ) -> str: 
    if url.endswith('/'):
        return url[:-1]
    if url.startswith('https://'):
        return url[len('https://'):]
    if url.startswith('http://'):
        return url[len('http://'):]
    return url
def get_h1_from_html(html :str) -> str :
    start_tag = '<h1>'
    end_tag = '</h1>'
    start_index = html.find(start_tag)
    end_index = html.find(end_tag)
    if start_index == -1 or end_index == -1:
        return None
    start_index += len(start_tag)
    return html[start_index:end_index].strip()

def get_urls_from_html(html, base_url):
    urls = []
    soup = BeautifulSoup(html, 'html.parser')
    for a_tag in soup.find_all('a', href=True):
        href = a_tag['href']
        if href.startswith('/'):
            href = base_url + href
        urls.append(href)
    return urls
def get_images_from_html(html , base_url):
    images = []
    soup = BeautifulSoup(html, 'html.parser')
    for img_tag in soup.find_all('img', src=True):
        src = img_tag['src']
        if src.startswith('/'):
            src = base_url + src
        images.append(src)
    return images
def get_first_p_from_html(html): 
    start_tag = '<p>'
    end_tag = '</p>'
    start_index = html.find(start_tag)
    end_index = html.find(end_tag)
    if start_index == -1 or end_index == -1:
        return None
    start_index += len(start_tag)
    return html[start_index:end_index].strip()
def extract_page_data(html, page_url):
    return {
        'url': normalize_url(page_url),
        'h1': get_h1_from_html(html),
        'outgoing_links': get_urls_from_html(html, page_url),
        'images': get_images_from_html(html, page_url),
        'first_paragraph': get_first_p_from_html(html)
    }
def get_html(url):
    try:
        response = requests.get(url)
    except Exception as e:
        raise Exception(f"network error while fetching {url}: {e}")

    if response.status_code > 399:
        raise Exception(f"<{url}> : got HTTP error: {response.status_code} {response.reason}")

    content_type = response.headers.get("content-type", "")
    if "text/html" not in content_type:
        raise Exception(f"<{url}> :got non-HTML response: {content_type}")

    return response.text
def safe_get_html(url):
    try:
        return get_html(url)
    except Exception as e:
        print(f"Error: {e}")
        return None

