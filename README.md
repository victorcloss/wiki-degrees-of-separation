# Wikipedia degrees of separation

![CI](https://github.com/victorcloss/wiki-degrees-of-separation/actions/workflows/ci.yml/badge.svg)

How many links apart are two people on Portuguese Wikipedia? This project crawls biography pages, builds a graph of who links to whom, and finds the shortest path between any two people with BFS.

## How it works

**1. Crawler (`wiki_crawler.py`)**
- Starts from pt.wikipedia.org and explores links with a queue
- Keeps only pages that look like biographies
- Saves each page as HTML in `wikipedia_pessoas/`, with retries, a pause between requests, backoff on rate limits, progress logging, and a clean stop on Ctrl+C
- Identifies itself with a descriptive User-Agent, as the [Wikimedia User-Agent policy](https://meta.wikimedia.org/wiki/User-Agent_policy) asks

**2. Degrees of separation (`graus_sep.py`)**
- Parses every saved page with BeautifulSoup and keeps only the links that point to other people in the collection
- Builds a directed graph: person, then the people they link to
- Finds the shortest path between two people with breadth-first search and prints the chain, for example A, then B, then C means 2 degrees
- Interactive mode with partial name search, graph statistics, and a debug view of each person's connections

## Stack

Python, requests, BeautifulSoup, collections (deque, defaultdict), pytest, GitHub Actions

## Run it

```bash
pip install -r requirements.txt
python wiki_crawler.py 200 # collects 200 people into wikipedia_pessoas/ (default 1000)
python graus_sep.py        # loads the pages and opens the interactive mode
```

The repo already includes a sample of about 230 collected pages, so `graus_sep.py` works right away.

## Tests

```bash
pytest -q
```

The tests build a tiny fake Wikipedia in a temp folder and check that the graph only keeps links to people in the collection, that BFS finds the shortest chain, and that unreachable or one-way connections are handled. They run on every push with GitHub Actions.

## Limitations

- Links are directed: A linking to B does not mean B links to A, so the distance from A to B can differ from B to A.
- When a link does not match a saved person exactly, the matcher falls back to substring matching, which can create a few false connections with short names.
- The search stops at 6 degrees.
