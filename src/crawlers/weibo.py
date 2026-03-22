"""Weibo crawler for hot search topics."""
import requests
from typing import List, Dict, Any
from .base import BaseCrawler
from ..utils.logger import logger


class WeiboCrawler(BaseCrawler):
    """Crawler for Weibo hot search."""

    def __init__(self, config: Dict[str, Any] = None):
        """Initialize Weibo crawler."""
        super().__init__(config)
        self.api_url = "https://weibo.com/ajax/side/hotSearch"
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Referer': 'https://weibo.com'
        })

    def fetch_hot_list(self, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Fetch hot topics from Weibo.

        Args:
            limit: Maximum number of topics to fetch

        Returns:
            List of article dictionaries
        """
        articles = []

        try:
            def make_request():
                response = self.session.get(self.api_url, timeout=10)
                response.raise_for_status()
                return response.json()

            data = self._make_request_with_retry(make_request)
            if not data:
                logger.error("Failed to fetch data from Weibo API")
                return articles

            hot_list = data.get('data', {}).get('realtime', [])
            logger.info(f"Fetched {len(hot_list)} topics from Weibo")

            for item in hot_list[:limit]:
                try:
                    title = item.get('word', '')
                    if not title:
                        continue

                    # Weibo hot search is mostly just titles/trends
                    # We'll use the title as content since there's no full article
                    content = f"#{title}# - {item.get('note', '')}"

                    # Build URL from the topic
                    topic_encoded = requests.utils.quote(title)
                    url = f"https://s.weibo.com/weibo?q={topic_encoded}"

                    # Extract metrics
                    category = item.get('category', '')
                    metrics = {
                        'rank': item.get('rank', 0),
                        'hot_score': item.get('num', 0),
                        'category': category
                    }

                    # Try to extract tags from category
                    tags = [category] if category else []

                    article = self._standardize_output(
                        title=title,
                        content=content,
                        url=url,
                        metrics=metrics,
                        tags=tags,
                        extra_data={
                            'note': item.get('note', ''),
                            'icon_desc': item.get('icon_desc', '')
                        }
                    )

                    articles.append(article)
                    logger.debug(f"Processed topic: {title}")

                except Exception as e:
                    logger.warning(f"Error processing topic: {e}")
                    continue

            logger.info(f"Successfully processed {len(articles)} topics from Weibo")

        except Exception as e:
            logger.error(f"Error fetching Weibo hot search: {e}")

        return articles
