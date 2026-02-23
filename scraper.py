import asyncio
import logging
import time
from httpx import AsyncClient
from typing import List, Dict, Any

from config import PROXY_URL, MAX_RETRIES, TIMEOUT_SECONDS, TARGET_URL, IP_CHECK_URL, HEADERS
from proxy_manager import ProxyManager
from utils import with_retry, export_to_csv, export_to_json

# Configure structured logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class RemoteOkScraper:
    def __init__(self):
        self.proxy_manager = ProxyManager(PROXY_URL)
        self.jobs_collected = 0
        self.total_response_time = 0.0
        self.successful_requests = 0

    async def verify_ip(self, client: AsyncClient) -> None:
        """
        Calls httpbin to verify the outgoing IP address.
        """
        try:
            logger.info(f"Verifying outgoing IP via {IP_CHECK_URL}...")
            response = await client.get(IP_CHECK_URL)
            response.raise_for_status()
            data = response.json()
            logger.info(f"Verification successful. Outgoing IP: {data.get('origin')}")
        except Exception as e:
            logger.error(f"Failed to verify IP: {e}")
            raise

    async def fetch_api_data(self, client: AsyncClient, url: str) -> List[Dict[str, Any]]:
        """
        Fetches the JSON API data of the target URL.
        """
        start_time = time.time()
        logger.info(f"Fetching API data from {url}...")
        
        response = await client.get(url)
        response.raise_for_status()
        
        duration = time.time() - start_time
        self.total_response_time += duration
        self.successful_requests += 1
        
        logger.info(f"Successfully fetched API data from {url} in {duration:.2f} seconds.")
        return response.json()

    def parse_jobs(self, json_data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Parses the JSON data and extracts job listings.
        """
        logger.info("Parsing JSON data...")
        jobs = []
        
        # RemoteOK API returns metadata in the first element, followed by job objects
        for item in json_data:
            # Skip non-job metadata items
            if 'position' not in item or 'company' not in item:
                continue
                
            try:
                # Job Title
                title = item.get('position', 'N/A')
                
                # Company
                company = item.get('company', 'N/A')
                
                # Job URL
                job_url = item.get('url', 'N/A')
                
                # Location
                location = item.get('location', 'N/A')
                
                # Tags
                tags_raw = item.get('tags', [])
                tags = ", ".join(tags_raw) if isinstance(tags_raw, list) else str(tags_raw)

                jobs.append({
                    "title": title,
                    "company": company,
                    "location": location,
                    "tags": tags,
                    "url": job_url
                })
            except Exception as e:
                logger.warning(f"Failed to parse a job item: {e}")
                
        self.jobs_collected = len(jobs)
        logger.info(f"Found {self.jobs_collected} jobs.")
        return jobs

    async def run(self) -> None:
        """
        Main execution flow.
        """
        logger.info("Starting RemoteOK job scraper...")
        
        try:
            async with self.proxy_manager.get_client(timeout=TIMEOUT_SECONDS, headers=HEADERS) as client:
                # 1. Verify IP
                await with_retry(self.verify_ip, MAX_RETRIES, client)
                
                # 2. Fetch API Data
                json_data = await with_retry(self.fetch_api_data, MAX_RETRIES, client, TARGET_URL)
                
                # 3. Parse Data
                jobs = self.parse_jobs(json_data)
                
                # 4. Export Data
                if jobs:
                    export_to_csv(jobs)
                    export_to_json(jobs)
                
                # 5. Output Summary
                self._print_summary()
                
        except Exception as e:
            logger.error(f"Scraper terminated with an error: {e}")
            
    def _print_summary(self) -> None:
        """
        Prints the final performance summary.
        """
        avg_time = (self.total_response_time / self.successful_requests) if self.successful_requests > 0 else 0.0
        
        logger.info("=========================================")
        logger.info("SCRAPE SUMMARY")
        logger.info("=========================================")
        logger.info(f"Jobs Collected    : {self.jobs_collected}")
        logger.info(f"Avg Response Time : {avg_time:.2f} seconds")
        logger.info("=========================================")


if __name__ == "__main__":
    scraper = RemoteOkScraper()
    asyncio.run(scraper.run())
