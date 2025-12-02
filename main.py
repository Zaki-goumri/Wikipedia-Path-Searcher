import time
from urllib.parse import unquote

from scripts.html_parser import fetch_html
from scripts.links_extractor import extract_main_article_links
from scripts.links_embadding import get_link_embeddings, model

def get_title_from_url(url: str) -> str:
    return unquote(url.split('/')[-1]).replace('_', ' ')

def find_path_greedy(start_url: str, end_url: str, max_path_length: int = 200):
    start_title = get_title_from_url(start_url)
    end_title = get_title_from_url(end_url)
    print(f"Searching for a path from '{start_title}' to '{end_title}' using a greedy search...")

    target_embedding = model.encode([end_title], convert_to_tensor=True, show_progress_bar=False)
    
    path = [start_url]
    visited = {start_url}
    current_url = start_url

    for i in range(max_path_length):
        current_title = get_title_from_url(current_url)
        print(f"Visiting ({i+1}/{max_path_length}): {current_title}")

        if current_url == end_url:
            print("\nPath found!")
            return path

        html_content = fetch_html(current_url)
        if not html_content:
            print("Could not fetch content, stopping.")
            return None

        links = extract_main_article_links(html_content, current_url)
        
        unvisited_links = [link for link in links if link['url'] not in visited]

        if not unvisited_links:
            print("Dead end: no new links to follow.")
            return None
        
        link_texts = [link['text'] for link in unvisited_links]
        similarity_scores = get_link_embeddings(link_texts, target_embedding)

        best_link_index = max(range(len(similarity_scores)), key=similarity_scores.__getitem__)
        
        best_link = unvisited_links[best_link_index]
        
        current_url = best_link['url']
        visited.add(current_url)
        path.append(current_url)

    print(f"No path found within {max_path_length} steps.")
    return None

if __name__ == '__main__':

    START_URL = "https://en.wikipedia.org/wiki/Potato"
    END_URL = "https://en.wikipedia.org/wiki/Barack_Obama"

    start_time = time.time()
    path = find_path_greedy(START_URL, END_URL)
    end_time = time.time()

    if path:
        print(" -> ".join([get_title_from_url(url) for url in path]))
    
    print(f"\nSearch took {end_time - start_time:.2f} seconds.")
