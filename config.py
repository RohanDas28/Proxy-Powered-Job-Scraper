import os
from dotenv import load_dotenv

load_dotenv()

# Proxy configuration
PROXY_URL = os.getenv("PROXY_URL")

# Scraper configuration
MAX_RETRIES = int(os.getenv("MAX_RETRIES", 3))
TIMEOUT_SECONDS = int(os.getenv("TIMEOUT_SECONDS", 10))

# Target URLs
TARGET_URL = "https://remoteok.com/api?tag=dev"
IP_CHECK_URL = "https://httpbin.org/ip"

# Headers to mimic a standard browser request and show educational intent
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 (Educational Project)",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5",
}
