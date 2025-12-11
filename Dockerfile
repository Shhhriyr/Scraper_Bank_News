FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Create directory for data to ensure permissions (though not strictly necessary as script creates it)
RUN mkdir -p scraped_data

CMD ["python", "scraper_multithread.py"]
