
import sys 
from AsyncCrawler import crawl_site_async
from csv_report import write_csv_report
import asyncio
async def main():
    print("Hello from www!")
    args = sys.argv
    if len(args) < 4:
        print("Usage : uv run  main.py <base_url> <max_pages> <max_concurrency>")
        sys.exit(1)
    if len(args) > 4:
        print("too many arguments provided")
        sys.exit(1)
    if not args[1].startswith("http"):
        print("please provide a full URL, including http:// or https://")
        sys.exit(1)
    if not args[2].isdigit() or not args[3].isdigit():
        print("max_pages and max_concurrency must be integers")
        sys.exit(1)
    max_pages = int(args[2])
    max_concurrency = int(args[3])  

    base_url = args[1]
    print(f"starting crawl of: {base_url}...")
    page_data = await crawl_site_async(base_url , max_pages , max_concurrency)
    for page in page_data.values():
       print(f"Found {len(page['outgoing_links'])} outgoing links on {page['url']}")
    write_csv_report('report.csv', page_data)
    print("Report written to report.csv")
    sys.exit(0)
if __name__ == "__main__":
    asyncio.run(main())
