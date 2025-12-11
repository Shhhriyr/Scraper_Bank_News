# Scraper Bank News

A Python-based web scraper designed to extract news articles from `akhbarbank.com`. It supports multithreading for faster execution.

## Features

- **Multithreaded Scraping**: Uses multiple workers to scrape pages concurrently.
- **Resilient**: Handles 404 errors gracefully to stop execution when no more pages are found.
- **Clean Output**: Saves extracted content into individual text files.

## Files

- `scraper.py`: Single-threaded version of the scraper.
- `scraper_multithread.py`: Multi-threaded version (recommended).
- `requirements.txt`: List of dependencies.
- `Dockerfile`: Configuration for running the scraper in a Docker container.

## Installation & Usage

### 1. Local Execution

**Prerequisites:**
- Python 3.x

**Steps:**
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the scraper:
   ```bash
   python scraper_multithread.py
   ```
   The scraped files will be saved in the `scraped_data` directory.

### 2. Docker Execution

**Build the image:**
```bash
docker build -t bank-scraper .
```

**Run the container:**
To persist the scraped data, mount a volume:
```bash
docker run -v $(pwd)/scraped_data:/app/scraped_data bank-scraper
```
(On Windows PowerShell, use `${PWD}` instead of `$(pwd)`):
```powershell
docker run -v ${PWD}/scraped_data:/app/scraped_data bank-scraper
```

## Configuration

You can modify the following constants in `scraper_multithread.py`:
- `START_PAGE`: The page number to start scraping from (default: 4).
- `MAX_WORKERS`: Number of concurrent threads (default: 10).
