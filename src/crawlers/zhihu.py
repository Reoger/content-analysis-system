"""Zhihu crawler for hot articles."""
import requests
from typing import List, Dict, Any
from .base import BaseCrawler
from ..utils.logger import logger


class ZhihuCrawler(BaseCrawler):
    """Crawler for Zhihu hot articles."""

    def __init__(self, config: Dict[str, Any] = None):
        """Initialize Zhihu crawler."""
        super().__init__(config)
        self.api_url = "https://www.zhihu.com/api/v3/feed/topstory/hot-lists/total"
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        })

    def fetch_hot_list(self, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Fetch hot articles from Zhihu.

        Args:
            limit: Maximum number of articles to fetch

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
                logger.error("Failed to fetch data from Zhihu API")
                return articles

            hot_list = data.get('data', [])
            logger.info(f"Fetched {len(hot_list)} articles from Zhihu")

            for item in hot_list[:limit]:
                try:
                    target = item.get('target', {})
                    question = target.get('question', {})
                    answer = target.get('question', {}) if target.get('type') == 'answer' else target

                    # Extract title and content
                    title = question.get('title', target.get('title', ''))

                    # For answers, get the answer content; for articles, get the excerpt
                    if target.get('type') == 'answer':
                        content = target.get('excerpt', target.get('content', ''))
                    else:
                        content = target.get('excerpt', target.get('content', ''))

                    url = target.get('url', f"https://www.zhihu.com/question/{question.get('id')}")

                    # Extract metrics
                    metrics = {
                        'heat': item.get('detail_text', '').replace('热', '').strip(),
                        'views': target.get('view_count', 0),
                        'votes': target.get('voteup_count', 0),
                        'comments': target.get('comment_count', 0)
                    }

                    # Extract tags
                    tags = []
                    if 'topics' in target:
                        tags = [topic.get('name', '') for topic in target.get('topics', [])]

                    article = self._standardize_output(
                        title=title,
                        content=content,
                        url=url,
                        metrics=metrics,
                        tags=tags,
                        extra_data={
                            'type': target.get('type', 'unknown'),
                            'author': target.get('author', {}).get('name', ''),
                            'created': target.get('created', 0)
                        }
                    )

                    articles.append(article)
                    logger.debug(f"Processed article: {title[:50]}...")

                except Exception as e:
                    logger.warning(f"Error processing article: {e}")
                    continue

            logger.info(f"Successfully processed {len(articles)} articles from Zhihu")

        except Exception as e:
            logger.error(f"Error fetching Zhihu hot list: {e}")

        return articles
