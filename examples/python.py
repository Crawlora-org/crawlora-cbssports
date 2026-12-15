import os

from crawlora_cbssports import CBSSportsClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with CBSSportsClient(api_key=api_key) as client:
    news = client.news()
    print('news', news)
    sections = client.sections()
    print('sections', sections)
