import requests
from bs4 import BeautifulSoup
import os
import concurrent.futures
import threading
import time

# Configuration
START_PAGE = 90000
MAX_WORKERS = 10
SAVE_DIR = "scraped_data"

# Create directory
os.makedirs(SAVE_DIR, exist_ok=True)

# Event to stop processing on 404 or user interrupt
stop_event = threading.Event()

def scrape_page(page_num):
    if stop_event.is_set():
        return

    url = f"https://www.akhbarbank.com/news/{page_num}"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)

        if response.status_code == 200:
            soup = BeautifulSoup(response.content, 'html.parser')
            content_div = soup.find('div', id='doctextarea')

            if content_div:
                text_content = content_div.get_text(strip=True)
                if text_content:
                    filename = os.path.join(SAVE_DIR, f"{page_num}.txt")
                    with open(filename, "w", encoding="utf-8") as f:
                        f.write(text_content)
                    print(f"✅ Page {page_num} saved.")
                else:
                    print(f"⚠️ Page {page_num} empty content.")
            else:
                print(f"⚠️ Page {page_num} content div not found.")
        
        elif response.status_code == 404:
            print(f"❌ Page {page_num} not found (404). Stopping...")
            stop_event.set()
        else:
            print(f"❌ Error {response.status_code} on page {page_num}")

    except Exception as e:
        print(f"❌ Error scraping page {page_num}: {e}")

def main():
    print(f"Starting multithreaded scraper with {MAX_WORKERS} workers...")
    print("Press Ctrl+C to stop.")

    with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        current_page = START_PAGE
        futures = set()
        
        try:
            while not stop_event.is_set():
                # Clean up completed futures to keep memory usage stable
                # and throttle submission if too many are pending
                while len(futures) >= MAX_WORKERS * 2:
                    done, futures = concurrent.futures.wait(futures, return_when=concurrent.futures.FIRST_COMPLETED)
                    if stop_event.is_set():
                        break
                
                if stop_event.is_set():
                    break

                future = executor.submit(scrape_page, current_page)
                futures.add(future)
                current_page += 1
                
        except KeyboardInterrupt:
            print("\nStopping by user request...")
            stop_event.set()
        
    print("Scraper finished.")

if __name__ == "__main__":
    main()
