"""Content analyzer orchestrator for batch analysis."""
from typing import List, Dict, Any
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
from .ai_factory import create_ai_client
from ..utils.config import Config
from ..utils.logger import logger


class ContentAnalyzer:
    """Orchestrates content analysis using AI (Claude or ZhipuAI)."""

    def __init__(self, config: Config = None):
        """
        Initialize content analyzer.

        Args:
            config: Configuration object
        """
        self.config = config or Config()
        self.ai_client = create_ai_client(self.config)
        logger.info("Content analyzer initialized")

    def analyze_articles(
        self,
        articles: List[Dict[str, Any]],
        max_workers: int = 3
    ) -> List[Dict[str, Any]]:
        """
        Analyze multiple articles concurrently.

        Args:
            articles: List of article dictionaries
            max_workers: Maximum number of concurrent analyses

        Returns:
            List of analysis results
        """
        if not articles:
            logger.warning("No articles to analyze")
            return []

        logger.info(f"Starting analysis of {len(articles)} articles with {max_workers} workers")

        results = []

        # Deduplicate articles based on URL
        unique_articles = self._deduplicate_articles(articles)
        logger.info(f"After deduplication: {len(unique_articles)} unique articles")

        # Analyze articles concurrently
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            future_to_article = {
                executor.submit(self._analyze_single_article, article): article
                for article in unique_articles
            }

            for future in as_completed(future_to_article):
                article = future_to_article[future]
                try:
                    analysis = future.result()
                    if analysis:
                        results.append(analysis)
                        logger.info(f"Successfully analyzed: {article['title'][:50]}...")
                except Exception as e:
                    logger.error(f"Error analyzing article {article.get('title', 'Unknown')}: {e}")

        logger.info(f"Analysis complete: {len(results)} articles analyzed successfully")
        return results

    def _analyze_single_article(self, article: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze a single article.

        Args:
            article: Article dictionary

        Returns:
            Analysis result with article metadata
        """
        try:
            analysis = self.ai_client.analyze_content(
                content=article.get('content', ''),
                title=article.get('title', ''),
                platform=article.get('platform', ''),
                url=article.get('url', '')
            )

            # Add article metadata to analysis
            result = {
                'article': article,
                'analysis': analysis,
                'analyzed_at': article.get('collected_at', '')
            }

            return result

        except Exception as e:
            logger.error(f"Error in _analyze_single_article: {e}")
            return None

    def _deduplicate_articles(self, articles: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Remove duplicate articles based on URL.

        Args:
            articles: List of articles

        Returns:
            Deduplicated list of articles
        """
        seen_urls = set()
        unique_articles = []

        for article in articles:
            url = article.get('url', '')
            if url and url not in seen_urls:
                seen_urls.add(url)
                unique_articles.append(article)
            elif not url:
                # If no URL, use title + content hash
                content_hash = hashlib.md5(
                    f"{article.get('title', '')}{article.get('content', '')}".encode()
                ).hexdigest()
                if content_hash not in seen_urls:
                    seen_urls.add(content_hash)
                    unique_articles.append(article)

        return unique_articles

    def get_top_analyses(
        self,
        analyses: List[Dict[str, Any]],
        limit: int = 10,
        min_score: int = 0
    ) -> List[Dict[str, Any]]:
        """
        Get top analyses by success score.

        Args:
            analyses: List of analysis results
            limit: Maximum number to return
            min_score: Minimum success score threshold

        Returns:
            Top analyses sorted by success score
        """
        filtered = [
            analysis for analysis in analyses
            if analysis.get('analysis', {}).get('success_score', 0) >= min_score
        ]

        sorted_analyses = sorted(
            filtered,
            key=lambda x: x.get('analysis', {}).get('success_score', 0),
            reverse=True
        )

        return sorted_analyses[:limit]

    def create_analysis_summary(
        self,
        analyses: List[Dict[str, Any]],
        max_analyses: int = 5
    ) -> str:
        """
        Create a text summary of analyses for content generation.

        Args:
            analyses: List of analysis results
            max_analyses: Maximum number of analyses to include

        Returns:
            Formatted summary string
        """
        top_analyses = self.get_top_analyses(analyses, limit=max_analyses)

        summary_parts = []
        for i, analysis in enumerate(top_analyses, 1):
            article = analysis['article']
            result = analysis['analysis']

            part = f"""
Analysis #{i}:
Article: {article['title']}
Platform: {article['platform']}
Success Score: {result.get('success_score', 'N/A')}/10

Title Analysis:
- Structure: {result.get('title_analysis', {}).get('structure', 'N/A')}
- Keywords: {', '.join(result.get('title_analysis', {}).get('keywords', []))}
- Emotional Trigger: {result.get('title_analysis', {}).get('emotional_trigger', 'N/A')}

Content Structure:
- Opening: {result.get('content_structure', {}).get('opening', 'N/A')}
- Body: {result.get('content_structure', {}).get('body', 'N/A')}
- Conclusion: {result.get('content_structure', {}).get('conclusion', 'N/A')}

Emotional Value:
- Primary Emotions: {', '.join(result.get('emotional_value', {}).get('primary_emotions', []))}
- Intensity: {result.get('emotional_value', {}).get('emotional_intensity', 'N/A')}

Spread Factors:
- Social Currency: {result.get('spread_factors', {}).get('social_currency', 'N/A')}
- Talkability: {result.get('spread_factors', {}).get('talkability', 'N/A')}

Target Audience:
- {result.get('target_audience', {}).get('demographics', 'N/A')}

Tags: {', '.join(result.get('key_tags', []))}
Success Reasons: {', '.join(result.get('success_reasons', []))}
"""
            summary_parts.append(part)

        return '\n'.join(summary_parts)
