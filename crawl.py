def normalize_url(url: str ) -> str: 
    if url.endswith('/'):
        return url[:-1]
    if url.startswith('https://'):
        return url[len('https://'):]
    if url.startswith('http://'):
        return url[len('http://'):]
    print(url)
    return url
normalize_url("https://blog.boot.dev/path/") 