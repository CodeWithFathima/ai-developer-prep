import logging
import requests

logger = logging.getLogger(__name__)


def fetch_json(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        logger.info(f"Fetched {url}")
        return response.json()   
    except requests.exceptions.RequestException as e:
        logger.error(f"Failed to fetch {url}: {e}")
        return None   