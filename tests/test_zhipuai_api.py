#!/usr/bin/env python3
"""
Test script to verify ZhipuAI API is working.
"""
import os
import sys


def test_zhipuai_api_call():
    """Test actual ZhipuAI API call."""
    print("Testing ZhipuAI API call...")
    print("-" * 60)

    try:
        from src.utils.config import Config
        from src.analyzers.zhipuai_client import ZhipuAIClient

        # Initialize client
        config = Config()
        client = ZhipuAIClient(config)

        print("✅ ZhipuAI client initialized successfully")

        # Test a simple analysis
        print("\n📝 Testing content analysis...")

        test_article = {
            'title': '如何在职场中快速成长',
            'content': '在职场中，快速成长需要做到以下几点：1. 主动学习，不断提升技能；2. 建立良好的人际关系；3. 勇于承担责任；4. 保持积极心态。通过这些方法，你能在职场中脱颖而出。',
            'platform': 'test',
            'url': 'https://example.com/test'
        }

        print(f"Article: {test_article['title']}")
        print(f"Content: {test_article['content'][:50]}...")

        # Call analyze_content
        analysis = client.analyze_content(
            content=test_article['content'],
            title=test_article['title'],
            platform=test_article['platform'],
            url=test_article['url']
        )

        print("\n✅ Analysis completed successfully!")
        print("\n📊 Analysis Results:")
        print(f"  Success Score: {analysis.get('success_score', 'N/A')}/10")
        print(f"  Title Structure: {analysis.get('title_analysis', {}).get('structure', 'N/A')}")
        print(f"  Keywords: {', '.join(analysis.get('title_analysis', {}).get('keywords', []))}")
        print(f"  Tags: {', '.join(analysis.get('key_tags', []))}")

        # Test content generation
        print("\n✨ Testing content generation...")

        analysis_summary = f"""
Reference Article:
Title: {test_article['title']}
Success Score: {analysis.get('success_score', 'N/A')}/10
Pattern: {analysis.get('title_analysis', {}).get('structure', 'N/A')}
"""

        generated = client.generate_content(
            analysis_summary=analysis_summary,
            reference_count=1
        )

        print("\n✅ Content generation completed!")
        print("\n📝 Generated Content:")
        print(f"  Title: {generated.get('title', 'Untitled')}")
        print(f"  Content: {generated.get('content', '')[:100]}...")
        print(f"  Tags: {', '.join(generated.get('tags', []))}")

        print("\n" + "=" * 60)
        print("🎉 All API tests passed! ZhipuAI is working perfectly.")
        print("=" * 60)

        return True

    except Exception as e:
        print(f"\n❌ API test failed: {e}")
        print("\nTroubleshooting:")
        print("1. Check if API key is correct")
        print("2. Verify you have balance in your ZhipuAI account")
        print("3. Check internet connection")
        print("4. Try again later if API is rate limiting")
        return False


def main():
    """Run API test."""
    print("=" * 60)
    print("ZHIPUAI API VERIFICATION TEST")
    print("=" * 60)
    print()

    success = test_zhipuai_api_call()

    if success:
        print("\n✅ Your ZhipuAI configuration is working!")
        print("\nYou can now run:")
        print("  python3 main.py --full-pipeline")
        return 0
    else:
        print("\n❌ API test failed. Please check the error above.")
        return 1


if __name__ == '__main__':
    sys.exit(main())
