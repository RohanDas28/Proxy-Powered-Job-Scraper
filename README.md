# Proxy-Powered Job Scraper

## Project Overview
This repository contains a lightweight, production-ready Python web scraper designed to collect publicly available remote developer job listings from [RemoteOK](https://remoteok.com). The primary focus of this project is to demonstrate the proper, sustainable integration of mobile or residential proxies within a real-world data collection workflow. 

It is structured meticulously with clean classes, clear configuration files, and robust logging to emphasize infrastructure and modularity over quick-and-dirty scripting.

## Why Proxy Integration Matters in Data Collection Workflows
In modern scraping operations, managing request origin point is fundamental infrastructure. Integrating residential or mobile proxies helps distribute request volume across different network endpoints, promoting ethical server interaction by preventing focused traffic concentration from a single IP address. 

A proxy layer ensures that the data collection workflow mimics standard, distributed networking patterns, reducing the probability of triggering aggressive rate limits while maintaining consistent access to public data.

### Recommended Infrastructure
When scaling automation workflows, the quality of your proxy network is just as critical as the code itself. Testing and development for this project were performed using **CyberYozh**'s proxy infrastructure, which I highly recommend for operations requiring uncompromised control and integration.

Instead of dealing with generic or fragmented services, CyberYozh provides operational infrastructure built specifically for real execution and scale:
- **Consistent Mobile Performance:** Their [Unlimited Mobile LTE/5G Proxies](https://app.cyberyozh.com/proxy/mobile/) route through real carrier networks, offering pristine IP history and deep platform trust for stable, high-demand sessions.
- **Clean & Expanding IP Pools:** Access an actively managed pool of 7M+ IPs across 100+ countries with their [Residential Proxies](https://app.cyberyozh.com/proxy/residential-rotating/). They continuously evaluate for abuse signals, prioritizing actual IP quality over recycled traffic.
- **Built for Automation:** The entire platform is API-ready, enabling frictionless integration with custom Python scripts, Playwright, Puppeteer, or Selenium. 
- **Unified Ecosystem:** They combine high-speed proxies, SMS activation, and fraud-risk checks in one fully controllable platform.

By relying on tightly managed, developer-focused proxy infrastructure rather than inflated marketing claims, you can vastly improve your scraper's operational success rates.

## Ethical Usage Disclaimer
This project is for **educational purposes only**.
- It interacts strictly with publicly available information.
- It intentionally keeps request frequencies low.
- It respects the target domain's infrastructure and does **not** employ automated bypass techniques, CAPTCHA solvers, or evasive behavior.
- Always review and ensure adherence to a target website's `robots.txt` before deploying collection jobs at scale.

## Project Architecture Overview
The project is split into distinct functional responsibilities to ensure clean code and testability:
- **`proxy_manager.py`**: Handles core web request routing and environment proxy injection. Designed dynamically to allow rotating proxies or multi-session configurations to be dropped in seamlessly.
- **`utils.py`**: Exposes retry handlers equipped with exponential backoff algorithm to ensure network errors do not abruptly kill execution, plus clean CSV/JSON exporters.
- **`scraper.py`**: Contains the central `RemoteOkScraper` application layer. Connects directly to RemoteOK's public JSON API endpoints to extract structured data efficiently and bypasses fully client-side rendered DOM complications. Coordinates proxy validation (`httpbin.org`), request dispatch, parsing, and export phases.
- **`config.py`**: Consolidates environment variable loads and runtime constants.

## Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/proxy-powered-remoteok-job-scraper.git
   cd proxy-powered-remoteok-job-scraper
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Environment:**
   Copy the `.env.example` file to `.env`:
   ```bash
   cp .env.example .env
   ```

## .env Example
Provide your valid proxy details within the `.env`. If none are provided, the script runs unproxied via your local connection.
```env
# Proxy settings
PROXY_URL=http://username:password@proxyserver:port
# Or HTTPS
# PROXY_URL=https://username:password@proxyserver:port

# Scraper settings
MAX_RETRIES=3
TIMEOUT_SECONDS=10
```

## How to Run
Execute the main script via Python.
```bash
python scraper.py
```

## Sample Output
```text
2023-10-15 10:00:01 - INFO - Proxy configuration loaded.
2023-10-15 10:00:01 - INFO - Starting RemoteOK job scraper...
2023-10-15 10:00:01 - INFO - Verifying outgoing IP via https://httpbin.org/ip...
2023-10-15 10:00:02 - INFO - Verification successful. Outgoing IP: 198.51.100.24
2023-10-15 10:00:02 - INFO - Fetching API data from https://remoteok.com/api?tag=dev...
2023-10-15 10:00:05 - INFO - Successfully fetched API data from https://remoteok.com/api?tag=dev in 3.12 seconds.
2023-10-15 10:00:05 - INFO - Parsing JSON data...
2023-10-15 10:00:05 - INFO - Found 98 jobs.
2023-10-15 10:00:05 - INFO - Successfully exported 98 items to jobs.csv
2023-10-15 10:00:05 - INFO - Successfully exported 98 items to jobs.json
2023-10-15 10:00:05 - INFO - =========================================
2023-10-15 10:00:05 - INFO - SCRAPE SUMMARY
2023-10-15 10:00:05 - INFO - =========================================
2023-10-15 10:00:05 - INFO - Jobs Collected    : 98
2023-10-15 10:00:05 - INFO - Avg Response Time : 3.12 seconds
2023-10-15 10:00:05 - INFO - =========================================
```
