import requests
from bs4 import BeautifulSoup
import os
import time

def scrape_akhbarbank(start_page=4):
    # Create a directory to save the files
    save_dir = "scraped_data"
    os.makedirs(save_dir, exist_ok=True)

    current_page = start_page
    
    # Header to mimic a real browser request (helps avoid being blocked)
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    print(f"Starting scraper from page {start_page}...")
    print("Press Ctrl+C to stop the script.")

    try:
        while True:
            url = f"https://www.akhbarbank.com/news/{current_page}"
            
            try:
                print(f"Fetching: {url}")
                response = requests.get(url, headers=headers, timeout=10)
                
                # Check if the page exists
                if response.status_code == 200:
                    soup = BeautifulSoup(response.content, 'html.parser')
                    
                    # Find the specific div with id="doctextarea"
                    content_div = soup.find('div', id='doctextarea')
                    
                    if content_div:
                        # Extract text and strip extra whitespace
                        text_content = content_div.get_text(strip=True)
                        
                        if text_content:
                            filename = os.path.join(save_dir, f"{current_page}.txt")
                            with open(filename, "w", encoding="utf-8") as f:
                                f.write(text_content)
                            print(f"✅ Saved: {filename}")
                        else:
                            print(f"⚠️ Page {current_page} content is empty.")
                    else:
                        print(f"⚠️ Could not find content div (id='doctextarea') on page {current_page}.")
                        # If we consistently don't find content, it might mean we reached the end, 
                        # but for now we continue as there might be gaps.
                
                elif response.status_code == 404:
                    print(f"❌ Page {current_page} not found (404). Stopping...")
                    break
                else:
                    print(f"❌ Error {response.status_code} on page {current_page}")

            except Exception as e:
                print(f"❌ Error occurred: {e}")

            # Increment page number
            current_page += 1
            
            # Add a small delay to be polite to the server
            time.sleep(1)

    except KeyboardInterrupt:
        print("\nScraper stopped by user.")

if __name__ == "__main__":
    scrape_akhbarbank()
