import asyncio
import csv
import json
import logging
from typing import Callable, Any, List, Dict

logger = logging.getLogger(__name__)

async def with_retry(func: Callable, max_retries: int = 3, *args, **kwargs) -> Any:
    """
    Executes an async function with exponential backoff retry logic.
    """
    for attempt in range(max_retries):
        try:
            return await func(*args, **kwargs)
        except Exception as e:
            if attempt == max_retries - 1:
                logger.error(f"Failed after {max_retries} attempts: {e}")
                raise
            
            wait_time = 2 ** attempt
            logger.warning(f"Attempt {attempt + 1} failed: {e}. Retrying in {wait_time} seconds...")
            await asyncio.sleep(wait_time)

def export_to_csv(data: List[Dict[str, Any]], filename: str = "jobs.csv") -> None:
    """
    Exports a list of dictionaries to a CSV file.
    """
    if not data:
        logger.warning("No data to export to CSV.")
        return

    keys = data[0].keys()
    try:
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            dict_writer = csv.DictWriter(f, fieldnames=keys)
            dict_writer.writeheader()
            dict_writer.writerows(data)
        logger.info(f"Successfully exported {len(data)} items to {filename}")
    except Exception as e:
        logger.error(f"Failed to export to CSV: {e}")

def export_to_json(data: List[Dict[str, Any]], filename: str = "jobs.json") -> None:
    """
    Exports a list of dictionaries to a JSON file.
    """
    if not data:
        logger.warning("No data to export to JSON.")
        return

    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        logger.info(f"Successfully exported {len(data)} items to {filename}")
    except Exception as e:
        logger.error(f"Failed to export to JSON: {e}")
