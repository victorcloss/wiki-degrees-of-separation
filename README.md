# Wikipedia degrees of separation

How many links apart are two people on Portuguese Wikipedia? This project crawls biography pages, builds a graph of who links to whom, and finds the shortest path between any two people with BFS.

## How it works

**1. Crawler (`wiki_crawler.py`)**
- Starts from pt.wikipedia.org and explores links with a queue
- Keeps only pages that look like biographies
- Saves each page as HTML in `wikipedia_pessoas/`, with retries, random delays between requests, progress logging, and a clean stop on Ctrl+C

**2. Degrees of separation (`graus_sep.py`)**
- Parses every saved page with BeautifulSoup and keeps only the links that point to other people in the collection
- Builds a directed graph: person, then the people they link to
- Finds the shortest path between two people with breadth-first search and prints the chain, for example A, then B, then C means 2 degrees
- Interactive mode with partial name search, graph statistics, and a debug view of each person's connections

## Stack

Python, requests, BeautifulSoup, collections (deque, defaultdict)

## Run it

```bash
pip install requests beautifulsoup4
python wiki_crawler.py     # collects pages into wikipedia_pessoas/
python graus_sep.py        # loads the pages and opens the interactive mode
```

The repo already includes a sample of about 230 collected pages, so `graus_sep.py` works right away.
