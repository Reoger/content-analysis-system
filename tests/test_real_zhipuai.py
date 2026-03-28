#!/usr/bin/env python3
"""
Test script using real ZhipuAI for content analysis and generation.
"""
import json
from datetime import datetime


def test_real_analysis_and_generation():
    """Test real content analysis and generation with ZhipuAI."""
    print("=" * 80)
    print("REAL ZHIPUAI TEST - Content Analysis & Generation")
    print("=" * 80)
    print()

    try:
        from src.utils.config import Config
        from src.analyzers.content_analyzer import ContentAnalyzer
        from src.publishers.file_publisher import FilePublisher
        from src.publishers.review import ContentReview

        # Test articles (real examples)
        test_articles = [
            {
                'platform': 'zhihu',
                'title': '30岁才开始学编程，晚吗？',
                'content': '很多人担心30岁开始学编程太晚了。其实，30岁正是学习编程的好时机。首先，你有更丰富的人生经验，这能帮助你更好地理解用户需求。其次，你的职业背景可能成为独特的优势。最后，学习编程不分年龄，关键在于坚持和正确的方法。本文分享了30岁学编程的具体路径和建议。',
                'url': 'https://zhihu.com/question/programming30',
                'metrics': {'views': 50000, 'votes': 2500},
                'tags': ['编程', '职业发展', '学习'],
                'collected_at': datetime.now().isoformat()
            },
            {
                'platform': 'weibo',
                'title': '远离那些消耗你的人',
                'content': '在生活中，我们经常会遇到消耗我们能量的人。识别这些人很重要：总是抱怨的、从不倾听的、只在乎自己的。远离他们，你的生活会更美好。相反，多和那些支持你、鼓励你的人在一起。这5个方法帮你识别和应对：1. 观察他们如何对待你的成功 2. 留意对话中的能量流动 3. 关注你的感受...',
                'url': 'https://weibo.com/toxic-people',
                'metrics': {'rank': 5, 'hot_score': 120000},
                'tags': ['人际关系', '心理健康', '成长'],
                'collected_at': datetime.now().isoformat()
            }
        ]

        print("📚 Test Articles:")
        for i, article in enumerate(test_articles, 1):
            print(f"{i}. {article['title']}")
            print(f"   Platform: {article['platform']}")
            print(f"   Content: {article['content'][:80]}...")
            print()

        # Initialize components
        print("🔧 Initializing components...")
        config = Config()
        analyzer = ContentAnalyzer(config)
        publisher = FilePublisher({'output_dir': 'data/generated', 'format': 'both'})
        review = ContentReview(require_approval=False)
        print("✅ Components initialized\n")

        # Phase 1: Analyze articles
        print("=" * 80)
        print("PHASE 1: ANALYZING CONTENT WITH ZHIPUAI")
        print("=" * 80)
        print()

        analyses = analyzer.analyze_articles(test_articles, max_workers=1)

        for i, analysis in enumerate(analyses, 1):
            article = analysis['article']
            result = analysis['analysis']

            print(f"📊 Analysis {i}: {article['title']}")
            print(f"   Success Score: {result.get('success_score', 'N/A')}/10")
            print(f"   Title Structure: {result.get('title_analysis', {}).get('structure', 'N/A')}")
            print(f"   Primary Emotions: {', '.join(result.get('emotional_value', {}).get('primary_emotions', []))}")
            print(f"   Tags: {', '.join(result.get('key_tags', []))}")
            print(f"   Success Reasons: {', '.join(result.get('success_reasons', [])[:3])}")
            print()

        if not analyses:
            print("❌ No analyses completed")
            return False

        # Phase 2: Generate new content
        print("=" * 80)
        print("PHASE 2: GENERATING NEW CONTENT")
        print("=" * 80)
        print()

        analysis_summary = analyzer.create_analysis_summary(analyses)

        generated = []
        for i in range(2):  # Generate 2 articles
            print(f"✨ Generating article {i + 1}/2...")

            try:
                result = analyzer.ai_client.generate_content(
                    analysis_summary=analysis_summary,
                    reference_count=len(analyses)
                )

                generated.append({
                    'content': result,
                    'references': analyses,
                    'generated_at': datetime.now().isoformat()
                })

                print(f"   ✅ Generated: {result.get('title', 'Untitled')}")
                print(f"   Tags: {', '.join(result.get('tags', []))}")
                print()

            except Exception as e:
                print(f"   ❌ Generation failed: {e}")
                continue

        if not generated:
            print("❌ No content generated")
            return False

        # Phase 3: Review and approve
        print("=" * 80)
        print("PHASE 3: REVIEWING CONTENT")
        print("=" * 80)
        print()

        approved = review.review_content(generated, edit_enabled=False)

        if not approved:
            print("❌ No content approved")
            return False

        # Phase 4: Publish
        print("=" * 80)
        print("PHASE 4: PUBLISHING CONTENT")
        print("=" * 80)
        print()

        publish_results = publisher.publish_batch(approved)

        published_count = sum(1 for r in publish_results if r['status'].value == 'published')
        print(f"✅ Published {published_count} articles\n")

        # Show generated files
        if published_count > 0:
            print("📁 Generated Files:")
            for result in publish_results:
                if result['status'].value == 'published':
                    for file_path in result['metadata'].get('files', []):
                        print(f"   ✓ {file_path}")
            print()

        # Summary
        print("=" * 80)
        print("SUMMARY")
        print("=" * 80)
        print(f"✅ Analyzed: {len(analyses)} articles")
        print(f"✅ Generated: {len(generated)} articles")
        print(f"✅ Approved: {len(approved)} articles")
        print(f"✅ Published: {published_count} articles")
        print()

        return True

    except Exception as e:
        print(f"❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """Run real ZhipuAI test."""
    success = test_real_analysis_and_generation()

    if success:
        print("🎉 Real ZhipuAI test completed successfully!")
        print("\nYou can now use the system with real data:")
        print("  python3 main.py --analyze-only --platforms zhihu --limit 2")
        print("  python3 main.py --generate-only")
        return 0
    else:
        print("❌ Test failed. Please check the errors above.")
        return 1


if __name__ == '__main__':
    import sys
    sys.exit(main())
