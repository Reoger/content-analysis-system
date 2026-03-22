"""Base crawler class for all platform crawlers."""
from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from datetime import datetime
import time
import random
from ..utils.logger import logger


class BaseCrawler(ABC):
    """Abstract base class for platform crawlers."""

    def __init__(self, config: Dict[str, Any] = None):
        """
        Initialize crawler.

        Args:
            config: Crawler configuration
        """
        self.config = config or {}
        self.platform_name = self.__class__.__name__.replace('Crawler', '').lower()
        logger.info(f"Initialized {self.__class__.__name__}")

    @abstractmethod
    def fetch_hot_list(self, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Fetch hot articles from the platform.

        Args:
            limit: Maximum number of articles to fetch

        Returns:
            List of article dictionaries with standardized format
        """
        pass

    def _standardize_output(
        self,
        title: str,
        content: str,
        url: str,
        metrics: Dict[str, Any] = None,
        tags: List[str] = None,
        extra_data: Dict[str, Any] = None
    ) -> Dict[str, Any]:
        """
        Create standardized output format.

        Args:
            title: Article title
            content: Article content
            url: Article URL
            metrics: Engagement metrics (views, likes, shares, etc.)
            tags: Article tags
            extra_data: Any additional platform-specific data

        Returns:
            Standardized article dictionary
        """
        return {
            'platform': self.platform_name,
            'title': title,
            'content': content,
            'url': url,
            'metrics': metrics or {},
            'tags': tags or [],
            'collected_at': datetime.now().isoformat(),
            'extra_data': extra_data or {}
        }

    def _make_request_with_retry(
        self,
        request_func,
        max_retries: int = 3,
        base_delay: float = 1.0
    ) -> Optional[Any]:
        """
        Make request with retry logic.

        Args:
            request_func: Function that makes the request
            max_retries: Maximum number of retry attempts
            base_delay: Base delay between retries (seconds)

        Returns:
            Response or None if all retries fail
        """
        for attempt in range(max_retries):
            try:
                return request_func()
            except Exception as e:
                if attempt < max_retries - 1:
                    delay = base_delay * (2 ** attempt) + random.uniform(0, 1)
                    logger.warning(f"Request failed (attempt {attempt + 1}/{max_retries}): {e}. Retrying in {delay:.2f}s...")
                    time.sleep(delay)
                else:
                    logger.error(f"All {max_retries} retry attempts failed: {e}")
                    return None

    def _add_jitter_delay(self, base_delay: float = 1.0):
        """
        Add random delay to avoid rate limiting.

        Args:
            base_delay: Base delay in seconds
        """
        delay = base_delay + random.uniform(0, 0.5)
        time.sleep(delay)
