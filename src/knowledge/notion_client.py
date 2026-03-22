"""Notion client for storing and retrieving article analyses."""
import time
from typing import List, Dict, Any, Optional
from notion_client import Client as NotionClient
from ..utils.config import Config
from ..utils.logger import logger


class NotionKnowledgeBase:
    """Interface to Notion database for storing analysis results."""

    def __init__(self, config: Config = None):
        """
        Initialize Notion client.

        Args:
            config: Configuration object
        """
        self.config = config or Config()
        notion_config = self.config.notion

        self.client = NotionClient(auth=notion_config['api_key'])
        self.database_id = notion_config['database_id']

        logger.info(f"Notion client initialized with database: {self.database_id}")

    def insert_article_analysis(self, analysis: Dict[str, Any]) -> Optional[str]:
        """
        Insert an article analysis into Notion.

        Args:
            analysis: Analysis result containing article and analysis data

        Returns:
            Page ID if successful, None otherwise
        """
        try:
            article = analysis['article']
            result = analysis['analysis']

            # Prepare page properties
            properties = self._prepare_page_properties(article, result)

            # Create page in database
            page = self.client.pages.create(
                parent={"database_id": self.database_id},
                properties=properties
            )

            page_id = page.get('id')
            logger.info(f"Successfully inserted article into Notion: {article['title'][:50]}...")

            # Rate limiting
            time.sleep(0.5)

            return page_id

        except Exception as e:
            logger.error(f"Error inserting article analysis into Notion: {e}")
            return None

    def insert_batch_analyses(
        self,
        analyses: List[Dict[str, Any]],
        delay: float = 0.5
    ) -> List[str]:
        """
        Insert multiple analyses into Notion.

        Args:
            analyses: List of analysis results
            delay: Delay between inserts to respect rate limits

        Returns:
            List of page IDs
        """
        page_ids = []

        logger.info(f"Inserting {len(analyses)} analyses into Notion with {delay}s delay")

        for i, analysis in enumerate(analyses, 1):
            try:
                page_id = self.insert_article_analysis(analysis)
                if page_id:
                    page_ids.append(page_id)

                logger.info(f"Progress: {i}/{len(analyses)}")

                # Rate limiting
                time.sleep(delay)

            except Exception as e:
                logger.error(f"Error inserting analysis {i}/{len(analyses)}: {e}")
                continue

        logger.info(f"Successfully inserted {len(page_ids)}/{len(analyses)} analyses")
        return page_ids

    def query_articles(
        self,
        filters: Dict[str, Any] = None,
        limit: int = 10
    ) -> List[Dict[str, Any]]:
        """
        Query articles from Notion database.

        Args:
            filters: Filter conditions (platform, tags, min_score, etc.)
            limit: Maximum number of results

        Returns:
            List of articles with their properties
        """
        try:
            # Build query
            query = {
                "database_id": self.database_id,
                "page_size": min(limit, 100)  # Notion API limit
            }

            # Add filters if provided
            if filters:
                query["filter"] = self._build_filters(filters)

            # Execute query
            response = self.client.databases.query(**query)

            results = []
            for page in response.get('results', []):
                results.append(self._parse_page_properties(page))

            logger.info(f"Queried {len(results)} articles from Notion")
            return results

        except Exception as e:
            logger.error(f"Error querying articles from Notion: {e}")
            return []

    def get_top_articles(self, limit: int = 10, min_score: int = 7) -> List[Dict[str, Any]]:
        """
        Get top articles by success score.

        Args:
            limit: Maximum number of articles
            min_score: Minimum success score

        Returns:
            List of top articles sorted by score
        """
        # Query with score filter
        results = self.query_articles(
            filters={"min_score": min_score},
            limit=limit * 2  # Get more then sort
        )

        # Sort by success score
        sorted_results = sorted(
            results,
            key=lambda x: x.get('success_score', 0),
            reverse=True
        )

        return sorted_results[:limit]

    def _prepare_page_properties(
        self,
        article: Dict[str, Any],
        analysis: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Prepare Notion page properties from article and analysis.

        Args:
            article: Article data
            analysis: Analysis result

        Returns:
            Notion properties dict
        """
        properties = {
            "Title": {
                "title": [
                    {
                        "text": {
                            "content": article.get('title', 'Untitled')[:2000]  # Notion limit
                        }
                    }
                ]
            },
            "Platform": {
                "select": {
                    "name": article.get('platform', 'unknown').capitalize()
                }
            },
            "URL": {
                "url": article.get('url', '')
            },
            "Success Score": {
                "number": analysis.get('success_score', 0)
            }
        }

        # Add text fields
        title_analysis = analysis.get('title_analysis', {})
        if title_analysis:
            properties["Title Analysis"] = {
                "rich_text": [
                    {
                        "text": {
                            "content": f"Structure: {title_analysis.get('structure', 'N/A')}\n"
                                     f"Keywords: {', '.join(title_analysis.get('keywords', []))}\n"
                                     f"Emotional Trigger: {title_analysis.get('emotional_trigger', 'N/A')}\n"
                                     f"Characteristics: {title_analysis.get('characteristics', 'N/A')}"
                        }
                    }
                ]
            }

        content_structure = analysis.get('content_structure', {})
        if content_structure:
            properties["Content Structure"] = {
                "rich_text": [
                    {
                        "text": {
                            "content": f"Opening: {content_structure.get('opening', 'N/A')}\n"
                                     f"Body: {content_structure.get('body', 'N/A')}\n"
                                     f"Conclusion: {content_structure.get('conclusion', 'N/A')}"
                        }
                    }
                ]
            }

        # Add multi-select for tags
        tags = analysis.get('key_tags', [])
        if tags:
            properties["Tags"] = {
                "multi_select": [{"name": tag} for tag in tags[:5]]  # Notion limit
            }

        # Add multi-select for emotions
        emotional_value = analysis.get('emotional_value', {})
        primary_emotions = emotional_value.get('primary_emotions', [])
        if primary_emotions:
            properties["Emotional Value"] = {
                "multi_select": [{"name": emotion} for emotion in primary_emotions]
            }

        # Add target audience
        target_audience = analysis.get('target_audience', {})
        if target_audience:
            properties["Target Audience"] = {
                "rich_text": [
                    {
                        "text": {
                            "content": f"Demographics: {target_audience.get('demographics', 'N/A')}\n"
                                     f"Pain Points: {', '.join(target_audience.get('pain_points', []))}\n"
                                     f"Aspirations: {', '.join(target_audience.get('aspirations', []))}"
                        }
                    }
                ]
            }

        # Add date
        if article.get('collected_at'):
            properties["Collected At"] = {
                "date": {
                    "start": article['collected_at']
                }
            }

        return properties

    def _build_filters(self, filters: Dict[str, Any]) -> Dict[str, Any]:
        """
        Build Notion filter from filter dict.

        Args:
            filters: Filter conditions

        Returns:
            Notion filter object
        """
        conditions = []

        if 'platform' in filters:
            conditions.append({
                "property": "Platform",
                "select": {
                    "equals": filters['platform'].capitalize()
                }
            })

        if 'min_score' in filters:
            conditions.append({
                "property": "Success Score",
                "number": {
                    "greater_than_or_equal_to": filters['min_score']
                }
            })

        if len(conditions) == 1:
            return conditions[0]
        elif len(conditions) > 1:
            return {
                "and": conditions
            }
        else:
            return {}

    def _parse_page_properties(self, page: Dict[str, Any]) -> Dict[str, Any]:
        """
        Parse Notion page properties to dict.

        Args:
            page: Notion page object

        Returns:
            Parsed properties dict
        """
        properties = page.get('properties', {})
        parsed = {}

        # Helper to extract property values
        def get_value(prop_name, key):
            prop = properties.get(prop_name, {})
            if not prop:
                return None
            return prop.get(key, {}).get('content', prop.get(key, {}))

        # Extract common properties
        parsed['id'] = page.get('id')
        parsed['title'] = get_value('Title', 'title')
        parsed['platform'] = get_value('Platform', 'select')
        parsed['url'] = get_value('URL', 'url')
        parsed['success_score'] = get_value('Success Score', 'number')
        parsed['title_analysis'] = get_value('Title Analysis', 'rich_text')
        parsed['content_structure'] = get_value('Content Structure', 'rich_text')
        parsed['target_audience'] = get_value('Target Audience', 'rich_text')

        # Extract tags
        tags_prop = properties.get('Tags', {})
        if tags_prop and 'multi_select' in tags_prop:
            parsed['tags'] = [tag['name'] for tag in tags_prop['multi_select']]

        # Extract emotions
        emotions_prop = properties.get('Emotional Value', {})
        if emotions_prop and 'multi_select' in emotions_prop:
            parsed['emotional_value'] = [emotion['name'] for emotion in emotions_prop['multi_select']]

        return parsed
