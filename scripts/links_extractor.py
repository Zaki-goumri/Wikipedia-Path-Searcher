from bs4 import BeautifulSoup 
from urllib.parse import urljoin


WIKIPEDIA_BASE_URL = "https://en.wikipedia.org"
def extract_main_article_links(html_content: str, current_url: str) -> list[dict[str, str]]:
    soup = BeautifulSoup(html_content, 'lxml')
    links = []
    seen_urls = set()

    main_content_div = soup.find('div', id='mw-content-text')
    if not main_content_div:
        return links

    for a_tag in main_content_div.find_all('a', href=True):
        href = a_tag['href']
        text = a_tag.get_text().strip()

        if not text:
            continue

        if any(href.startswith(f"/wiki/{prefix}:") for prefix in ["File", "Help", "Template", "User", "Wikipedia"]):
            continue

        if not href.startswith('/wiki/'):
            continue

        if '#' in href and href.split('#')[0] == current_url.split('/')[-1]:
            continue

        full_url = urljoin(WIKIPEDIA_BASE_URL, href)
        
        if full_url not in seen_urls:
            links.append({'url': full_url, 'text': text})
            seen_urls.add(full_url)

    return links
