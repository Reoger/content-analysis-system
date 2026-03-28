#!/usr/bin/env python3
"""
Test script for Notion integration.
"""
import sys


def test_notion_connection():
    """Test Notion API connection and database access."""
    print("=" * 80)
    print("NOTION INTEGRATION TEST")
    print("=" * 80)
    print()

    try:
        from src.utils.config import Config
        from src.knowledge.notion_client import NotionKnowledgeBase

        # Initialize
        print("🔧 Initializing Notion client...")
        config = Config()
        notion = NotionKnowledgeBase(config)

        print("✅ Notion client initialized")
        print(f"   Database ID: {config.get('notion.database_id')}")
        print()

        # Test database query
        print("📊 Testing database query...")
        results = notion.query_articles(limit=5)

        print(f"✅ Query successful: {len(results)} articles found")
        print()

        if results:
            print("📋 Recent articles:")
            for i, article in enumerate(results[:3], 1):
                title = article.get('title', 'Untitled')
                platform = article.get('platform', 'Unknown')
                score = article.get('success_score', 'N/A')
                print(f"   {i}. {title}")
                print(f"      Platform: {platform}, Score: {score}")
        else:
            print("   Database is empty (this is normal for new databases)")
            print("   You can add articles by running the full pipeline")

        print()
        print("=" * 80)
        print("🎉 Notion integration test passed!")
        print("=" * 80)

        return True

    except Exception as e:
        print(f"❌ Notion test failed: {e}")
        print()
        print("Troubleshooting:")
        print("1. Check if NOTION_API_KEY is set in .env")
        print("2. Verify the integration has access to your database")
        print("3. Ensure database ID is correct")
        print("4. Check database has required columns")
        print()
        print("Run setup guide:")
        print("   python3 setup_notion.py")
        return False


def main():
    """Run Notion test."""
    success = test_notion_connection()

    if success:
        print("\n✅ Your Notion configuration is working!")
        print("\nYou can now:")
        print("  python3 main.py --analyze-only --platforms zhihu --limit 2")
        print("  python3 main.py --full-pipeline")
        return 0
    else:
        print("\n❌ Notion test failed. Please follow the setup guide.")
        return 1


if __name__ == '__main__':
    sys.exit(main())
