"""Base publisher interface for all platform publishers."""
from abc import ABC, abstractmethod
from typing import List, Dict, Any
from enum import Enum
from ..utils.logger import logger


class PublishStatus(Enum):
    """Publishing status enum."""
    PENDING = "pending"
    APPROVED = "approved"
    PUBLISHED = "published"
    FAILED = "failed"
    SKIPPED = "skipped"


class BasePublisher(ABC):
    """Abstract base class for content publishers."""

    def __init__(self, config: Dict[str, Any] = None):
        """
        Initialize publisher.

        Args:
            config: Publisher configuration
        """
        self.config = config or {}
        self.platform_name = self.__class__.__name__.replace('Publisher', '').lower()
        logger.info(f"Initialized {self.__class__.__name__}")

    @abstractmethod
    def publish(self, content: Dict[str, Any]) -> Dict[str, Any]:
        """
        Publish content to the platform.

        Args:
            content: Content dictionary with title, content, tags, etc.

        Returns:
            Result dictionary with status, url, and metadata
        """
        pass

    @abstractmethod
    def validate_content(self, content: Dict[str, Any]) -> bool:
        """
        Validate content before publishing.

        Args:
            content: Content dictionary

        Returns:
            True if valid, False otherwise
        """
        pass

    def publish_batch(
        self,
        content_list: List[Dict[str, Any]],
        stop_on_error: bool = False
    ) -> List[Dict[str, Any]]:
        """
        Publish multiple content items.

        Args:
            content_list: List of content dictionaries
            stop_on_error: Stop publishing if an error occurs

        Returns:
            List of publish results
        """
        results = []

        for i, content in enumerate(content_list, 1):
            try:
                logger.info(f"Publishing content {i}/{len(content_list)}")

                # Validate content
                if not self.validate_content(content):
                    logger.warning(f"Content validation failed for item {i}")
                    results.append({
                        'status': PublishStatus.FAILED,
                        'error': 'Validation failed',
                        'content': content
                    })
                    if stop_on_error:
                        break
                    continue

                # Publish content
                result = self.publish(content)
                results.append(result)

                if result['status'] == PublishStatus.PUBLISHED:
                    logger.info(f"Successfully published: {content.get('title', 'Untitled')}")
                else:
                    logger.warning(f"Publish failed: {result.get('error', 'Unknown error')}")
                    if stop_on_error:
                        break

            except Exception as e:
                logger.error(f"Error publishing content {i}: {e}")
                results.append({
                    'status': PublishStatus.FAILED,
                    'error': str(e),
                    'content': content
                })
                if stop_on_error:
                    break

        # Summary
        published = sum(1 for r in results if r['status'] == PublishStatus.PUBLISHED)
        logger.info(f"Publishing complete: {published}/{len(content_list)} successful")

        return results

    def _create_result(
        self,
        status: PublishStatus,
        url: str = None,
        error: str = None,
        metadata: Dict[str, Any] = None
    ) -> Dict[str, Any]:
        """
        Create a standardized result dictionary.

        Args:
            status: Publish status
            url: Published content URL
            error: Error message if failed
            metadata: Additional metadata

        Returns:
            Result dictionary
        """
        return {
            'status': status,
            'url': url,
            'error': error,
            'metadata': metadata or {},
            'platform': self.platform_name
        }
