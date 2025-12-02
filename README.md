# Wikipedia Path Searcher

This project is a tool to find a path between two Wikipedia articles by following links. It uses a greedy search algorithm guided by semantic similarity.

## How it works

The script starts at a given Wikipedia article (the "start" article) and aims to reach another (the "end" an "article"). At each step, it analyzes all the links in the current article. It then chooses to follow the link whose text is most semantically similar to the title of the end article. This process is repeated until the end article is reached or a maximum number of steps is exceeded.

The semantic similarity is calculated using a sentence-transformer model, which converts the link texts and the target article's title into high-dimensional vectors (embeddings). The script then selects the link that has the highest cosine similarity to the target.

## How to use

1.  **Set the start and end articles:**
    Open the `main.py` file and modify the `START_URL` and `END_URL` variables to your desired Wikipedia articles.

    ```python
    START_URL = "https://en.wikipedia.org/wiki/Six-Day_War"
    END_URL = "https://en.wikipedia.org/wiki/United_States"
    ```

2.  **Run the script:**
    ```bash
    python main.py
    ```
The script will then print the path it finds, showing the title of each article it visits.

