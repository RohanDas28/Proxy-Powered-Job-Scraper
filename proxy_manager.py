import httpx
import logging
from typing import Optional

logger = logging.getLogger(__name__)

class ProxyManager:
    """
    Manages proxy configurations for httpx clients.
    """
    def __init__(self, proxy_url: Optional[str] = None):
        self.proxy_url = proxy_url
        if self.proxy_url:
            logger.info("Proxy configuration loaded.")
        else:
            logger.info("No proxy configuration provided; running with direct connection.")

    def get_proxies(self) -> Optional[dict]:
        """
        Returns the proxy dictionary required by httpx.
        """
        if not self.proxy_url:
            return None
        return {
            "http://": self.proxy_url,
            "https://": self.proxy_url
        }
    
    def get_client(self, timeout: int = 10, headers: Optional[dict] = None) -> httpx.AsyncClient:
        """
        Creates and returns an httpx.AsyncClient configured with the proxy.
        """
        # In httpx>=0.24.0, 'proxy' parameter handles both http/https natively
        if self.proxy_url:
            return httpx.AsyncClient(proxy=self.proxy_url, timeout=timeout, headers=headers)
        return httpx.AsyncClient(timeout=timeout, headers=headers)
