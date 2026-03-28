"""Content creator for generating derivative content."""
import json
from typing import List, Dict, Any
from ..analyzers.ai_factory import create_ai_client
from ..analyzers.content_analyzer import ContentAnalyzer
from ..knowledge.notion_client import NotionKnowledgeBase
from ..utils.config import Config
from ..utils.logger import logger


class ContentCreator:
    """Generates new content based on successful patterns."""

    def __init__(
        self,
        config: Config = None,
        notion_client: NotionKnowledgeBase = None,
        analyzer: ContentAnalyzer = None
    ):
        """
        Initialize content creator.

        Args:
            config: Configuration object
            notion_client: Notion client for fetching reference content
            analyzer: Content analyzer for processing
        """
        self.config = config or Config()
        self.notion = notion_client or NotionKnowledgeBase(self.config)
        self.analyzer = analyzer or ContentAnalyzer(self.config)
        self.ai_client = create_ai_client(self.config)

        self.reference_count = config.get('creation.reference_count', 3) if config else 3
        self.generate_count = config.get('creation.generate_count', 2) if config else 2

        logger.info("Content creator initialized")

    def generate_from_patterns(
        self,
        reference_count: int = None,
        generate_count: int = None,
        min_score: int = 7
    ) -> List[Dict[str, Any]]:
        """
        Generate new content based on top-performing articles.

        Args:
            reference_count: Number of reference articles to use
            generate_count: Number of new articles to generate
            min_score: Minimum success score for references

        Returns:
            List of generated articles
        """
        reference_count = reference_count or self.reference_count
        generate_count = generate_count or self.generate_count

        logger.info(f"Generating {generate_count} articles from {reference_count} references")

        # Fetch top articles from Notion
        references = self.notion.get_top_articles(
            limit=reference_count,
            min_score=min_score
        )

        if not references:
            logger.warning("No reference articles found in Notion. Generating from local analysis.")
            return []

        logger.info(f"Found {len(references)} reference articles from Notion")

        # Create analysis summary
        analysis_summary = self._create_analysis_summary(references)

        # Generate new content
        generated = []
        for i in range(generate_count):
            try:
                logger.info(f"Generating article {i + 1}/{generate_count}")

                result = self.ai_client.generate_content(
                    analysis_summary=analysis_summary,
                    reference_count=len(references)
                )

                generated.append({
                    'content': result,
                    'references': references,
                    'generated_at': self.config.get('current_time', '')  # Will be set by pipeline
                })

                logger.info(f"Generated article: {result.get('title', 'Untitled')}")

            except Exception as e:
                logger.error(f"Error generating article {i + 1}: {e}")
                continue

        logger.info(f"Successfully generated {len(generated)} articles")
        return generated

    def generate_from_local_analysis(
        self,
        analyses: List[Dict[str, Any]],
        generate_count: int = None
    ) -> List[Dict[str, Any]]:
        """
        Generate content from local analysis results (without Notion).

        Args:
            analyses: List of analysis results
            generate_count: Number of articles to generate

        Returns:
            List of generated articles
        """
        generate_count = generate_count or self.generate_count

        logger.info(f"Generating {generate_count} articles from local analysis")

        # Get top analyses
        top_analyses = self.analyzer.get_top_analyses(
            analyses,
            limit=self.reference_count,
            min_score=7
        )

        if not top_analyses:
            logger.warning("No high-quality analyses found for generation")
            return []

        # Create analysis summary
        analysis_summary = self.analyzer.create_analysis_summary(top_analyses)

        # Generate new content
        generated = []
        for i in range(generate_count):
            try:
                logger.info(f"Generating article {i + 1}/{generate_count}")

                result = self.ai_client.generate_content(
                    analysis_summary=analysis_summary,
                    reference_count=len(top_analyses)
                )

                generated.append({
                    'content': result,
                    'references': top_analyses,
                    'generated_at': ''
                })

                logger.info(f"Generated article: {result.get('title', 'Untitled')}")

            except Exception as e:
                logger.error(f"Error generating article {i + 1}: {e}")
                continue

        logger.info(f"Successfully generated {len(generated)} articles")
        return generated

    def _create_analysis_summary(self, references: List[Dict[str, Any]]) -> str:
        """
        Create analysis summary from Notion references.

        Args:
            references: List of article data from Notion

        Returns:
            Formatted summary string
        """
        summary_parts = []

        for i, ref in enumerate(references, 1):
            part = f"""
Analysis #{i}:
Article: {ref.get('title', 'Untitled')}
Platform: {ref.get('platform', 'Unknown')}
Success Score: {ref.get('success_score', 'N/A')}/10

Title Analysis:
{ref.get('title_analysis', 'N/A')}

Content Structure:
{ref.get('content_structure', 'N/A')}

Target Audience:
{ref.get('target_audience', 'N/A')}

Tags: {', '.join(ref.get('tags', []))}
"""
            summary_parts.append(part)

        return '\n'.join(summary_parts)

    def extract_patterns(self, analyses: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Extract common patterns from multiple analyses.

        Args:
            analyses: List of analysis results

        Returns:
            Dictionary of common patterns
        """
        patterns = {
            'title_structures': [],
            'content_structures': [],
            'emotional_triggers': [],
            'spread_factors': [],
            'tags': [],
            'target_audiences': []
        }

        for analysis in analyses:
            result = analysis.get('analysis', {})

            # Extract title patterns
            title_analysis = result.get('title_analysis', {})
            if title_analysis.get('structure'):
                patterns['title_structures'].append(title_analysis['structure'])

            # Extract content patterns
            content_structure = result.get('content_structure', {})
            if content_structure.get('body'):
                patterns['content_structures'].append(content_structure['body'])

            # Extract emotions
            emotional_value = result.get('emotional_value', {})
            patterns['emotional_triggers'].extend(
                emotional_value.get('primary_emotions', [])
            )

            # Extract tags
            patterns['tags'].extend(result.get('key_tags', []))

            # Extract audience
            target_audience = result.get('target_audience', {})
            if target_audience.get('demographics'):
                patterns['target_audiences'].append(target_audience['demographics'])

        # Get most common patterns
        from collections import Counter

        return {
            'common_title_structure': Counter(patterns['title_structures']).most_common(1)[0][0] if patterns['title_structures'] else None,
            'common_content_structure': Counter(patterns['content_structures']).most_common(1)[0][0] if patterns['content_structures'] else None,
            'top_emotions': [item[0] for item in Counter(patterns['emotional_triggers']).most_common(3)],
            'top_tags': [item[0] for item in Counter(patterns['tags']).most_common(10)]
        }
