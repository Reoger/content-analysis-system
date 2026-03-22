#!/usr/bin/env python3
"""
Multi-Platform Content Analysis & Automation System
Main CLI entry point
"""
import argparse
import sys
from datetime import datetime
from typing import List, Dict, Any

# Import all components
from src.utils.config import Config
from src.utils.logger import logger
from src.crawlers import CRAWLER_MAP
from src.analyzers import ContentAnalyzer
from src.knowledge import NotionKnowledgeBase
from src.creators import ContentCreator
from src.publishers import ContentReview, FilePublisher


class ContentPipeline:
    """Main pipeline orchestrator for content analysis and generation."""

    def __init__(self, config: Config = None):
        """
        Initialize pipeline.

        Args:
            config: Configuration object
        """
        self.config = config or Config()

        # Initialize components
        self.analyzer = ContentAnalyzer(self.config)
        self.notion = NotionKnowledgeBase(self.config)
        self.creator = ContentCreator(
            self.config,
            notion_client=self.notion,
            analyzer=self.analyzer
        )
        self.review = ContentReview(require_approval=True)
        self.file_publisher = FilePublisher(
            self.config.publishing.get('platforms', {}).get('file', {})
        )

        logger.info("Content pipeline initialized")

    def crawl_all_platforms(
        self,
        platforms: List[str] = None,
        limit: int = 10
    ) -> List[Dict[str, Any]]:
        """
        Crawl hot content from specified platforms.

        Args:
            platforms: List of platform names (None = all enabled)
            limit: Articles per platform

        Returns:
            List of all crawled articles
        """
        all_articles = []

        # Determine which platforms to crawl
        if platforms:
            platforms_to_crawl = [p for p in platforms if self.config.is_crawler_enabled(p)]
        else:
            platforms_to_crawl = [
                p for p in CRAWLER_MAP.keys()
                if self.config.is_crawler_enabled(p)
            ]

        if not platforms_to_crawl:
            logger.error("No enabled platforms found")
            return all_articles

        logger.info(f"Crawling {len(platforms_to_crawl)} platforms: {', '.join(platforms_to_crawl)}")

        # Crawl each platform
        for platform in platforms_to_crawl:
            try:
                crawler_class = CRAWLER_MAP.get(platform)
                if not crawler_class:
                    logger.warning(f"Crawler not found for platform: {platform}")
                    continue

                crawler = crawler_class()
                platform_limit = self.config.get_crawler_limit(platform) or limit

                logger.info(f"Crawling {platform} (limit: {platform_limit})...")
                articles = crawler.fetch_hot_list(limit=platform_limit)

                all_articles.extend(articles)
                logger.info(f"Got {len(articles)} articles from {platform}")

            except Exception as e:
                logger.error(f"Error crawling {platform}: {e}")
                continue

        logger.info(f"Total articles crawled: {len(all_articles)}")
        return all_articles

    def deduplicate_articles(self, articles: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Remove duplicate articles.

        Args:
            articles: List of articles

        Returns:
            Deduplicated list
        """
        seen_urls = set()
        unique_articles = []

        for article in articles:
            url = article.get('url', '')
            if url and url not in seen_urls:
                seen_urls.add(url)
                unique_articles.append(article)

        removed = len(articles) - len(unique_articles)
        if removed > 0:
            logger.info(f"Removed {removed} duplicate articles")

        return unique_articles

    def run_full_pipeline(
        self,
        platforms: List[str] = None,
        crawl_limit: int = 10,
        skip_publish: bool = False
    ) -> Dict[str, Any]:
        """
        Run the complete end-to-end pipeline.

        Args:
            platforms: Platforms to crawl (None = all enabled)
            crawl_limit: Articles per platform
            skip_publish: Skip publishing step

        Returns:
            Pipeline results summary
        """
        logger.info("=" * 80)
        logger.info("STARTING FULL PIPELINE")
        logger.info("=" * 80)

        results = {
            'crawled': 0,
            'analyzed': 0,
            'stored': 0,
            'generated': 0,
            'published': 0,
            'start_time': datetime.now().isoformat()
        }

        try:
            # Phase 1: Crawl content
            logger.info("\n🔍 Phase 1: Crawling content from platforms...")
            articles = self.crawl_all_platforms(platforms, limit=crawl_limit)
            results['crawled'] = len(articles)

            if not articles:
                logger.error("No articles crawled. Pipeline cannot continue.")
                return results

            # Deduplicate
            articles = self.deduplicate_articles(articles)

            # Phase 2: Analyze content
            logger.info("\n🧠 Phase 2: Analyzing content with Claude AI...")
            analyses = self.analyzer.analyze_articles(articles, max_workers=3)
            results['analyzed'] = len(analyses)

            if not analyses:
                logger.error("No analyses completed. Pipeline cannot continue.")
                return results

            # Phase 3: Store to Notion
            logger.info("\n💾 Phase 3: Storing analyses to Notion...")
            page_ids = self.notion.insert_batch_analyses(analyses, delay=0.5)
            results['stored'] = len(page_ids)

            # Phase 4: Generate new content
            logger.info("\n✨ Phase 4: Generating new content from patterns...")
            generated = self.creator.generate_from_local_analysis(analyses)
            results['generated'] = len(generated)

            if not generated:
                logger.warning("No content generated. Pipeline ending early.")
                return results

            # Phase 5: Review content
            logger.info("\n👀 Phase 5: Reviewing generated content...")
            approved = self.review.review_content(generated, edit_enabled=True)

            if not approved:
                logger.info("No content approved. Pipeline ending.")
                return results

            # Phase 6: Publish content
            if not skip_publish:
                logger.info("\n🚀 Phase 6: Publishing approved content...")
                publish_results = self.file_publisher.publish_batch(approved)
                published = sum(1 for r in publish_results if r['status'].value == 'published')
                results['published'] = published
            else:
                logger.info("\n⏭️  Phase 6: Publishing skipped")

            # Success
            results['end_time'] = datetime.now().isoformat()
            results['status'] = 'success'

            logger.info("\n" + "=" * 80)
            logger.info("PIPELINE COMPLETE")
            logger.info("=" * 80)
            logger.info(f"📊 Results:")
            logger.info(f"  Crawled: {results['crawled']} articles")
            logger.info(f"  Analyzed: {results['analyzed']} articles")
            logger.info(f"  Stored: {results['stored']} analyses")
            logger.info(f"  Generated: {results['generated']} articles")
            logger.info(f"  Published: {results['published']} articles")
            logger.info("=" * 80)

        except Exception as e:
            logger.error(f"Pipeline error: {e}")
            results['status'] = 'error'
            results['error'] = str(e)

        return results

    def run_crawl_only(self, platforms: List[str] = None, limit: int = 10) -> List[Dict[str, Any]]:
        """Run crawling phase only."""
        logger.info("Running crawl-only mode...")
        articles = self.crawl_all_platforms(platforms, limit=limit)
        logger.info(f"Crawled {len(articles)} articles")
        return articles

    def run_analyze_only(
        self,
        input_file: str = None,
        platforms: List[str] = None,
        limit: int = 10
    ) -> List[Dict[str, Any]]:
        """Run analysis phase only (crawls first if no input)."""
        logger.info("Running analyze-only mode...")

        if input_file:
            # Load from file (would need implementation)
            logger.error("File input not yet implemented")
            return []
        else:
            # Crawl then analyze
            articles = self.crawl_all_platforms(platforms, limit=limit)
            if not articles:
                return []

            analyses = self.analyzer.analyze_articles(articles)
            logger.info(f"Analyzed {len(analyses)} articles")
            return analyses

    def run_generate_only(self) -> List[Dict[str, Any]]:
        """Run generation phase only (uses Notion data)."""
        logger.info("Running generate-only mode...")

        generated = self.creator.generate_from_patterns()
        logger.info(f"Generated {len(generated)} articles")
        return generated


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description='Multi-Platform Content Analysis & Automation System',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py --full-pipeline
  python main.py --crawl-only --platforms zhihu weibo --limit 5
  python main.py --generate-only
        """
    )

    # Pipeline mode
    parser.add_argument(
        '--full-pipeline',
        action='store_true',
        help='Run complete end-to-end pipeline'
    )
    parser.add_argument(
        '--crawl-only',
        action='store_true',
        help='Run crawling phase only'
    )
    parser.add_argument(
        '--analyze-only',
        action='store_true',
        help='Run analysis phase only'
    )
    parser.add_argument(
        '--generate-only',
        action='store_true',
        help='Run content generation phase only'
    )

    # Options
    parser.add_argument(
        '--platforms',
        nargs='+',
        choices=['zhihu', 'weibo', 'xiaohongshu', 'douyin', 'wechat', 'toutiao'],
        help='Platforms to process (default: all enabled)'
    )
    parser.add_argument(
        '--limit',
        type=int,
        default=10,
        help='Articles per platform (default: 10)'
    )
    parser.add_argument(
        '--skip-publish',
        action='store_true',
        help='Skip publishing phase'
    )
    parser.add_argument(
        '--no-review',
        action='store_true',
        help='Auto-approve content without review'
    )

    args = parser.parse_args()

    # Validate arguments
    if not any([
        args.full_pipeline,
        args.crawl_only,
        args.analyze_only,
        args.generate_only
    ]):
        parser.print_help()
        print("\n⚠️  Please specify a pipeline mode (--full-pipeline, --crawl-only, etc.)")
        sys.exit(1)

    try:
        # Initialize pipeline
        config = Config()
        pipeline = ContentPipeline(config)

        # Override review setting
        if args.no_review:
            pipeline.review.require_approval = False

        # Run appropriate mode
        if args.full_pipeline:
            results = pipeline.run_full_pipeline(
                platforms=args.platforms,
                crawl_limit=args.limit,
                skip_publish=args.skip_publish
            )

            if results.get('status') == 'error':
                sys.exit(1)

        elif args.crawl_only:
            articles = pipeline.run_crawl_only(
                platforms=args.platforms,
                limit=args.limit
            )
            print(f"\n✅ Crawled {len(articles)} articles")

        elif args.analyze_only:
            analyses = pipeline.run_analyze_only(
                platforms=args.platforms,
                limit=args.limit
            )
            print(f"\n✅ Analyzed {len(analyses)} articles")

        elif args.generate_only:
            generated = pipeline.run_generate_only()
            print(f"\n✅ Generated {len(generated)} articles")

    except KeyboardInterrupt:
        logger.info("\n⚠️  Pipeline interrupted by user")
        sys.exit(130)
    except Exception as e:
        logger.error(f"❌ Fatal error: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
