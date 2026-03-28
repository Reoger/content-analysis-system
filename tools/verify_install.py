#!/usr/bin/env python3
"""
Verification script to test system installation and components.
"""
import sys
import os

def check_dependencies():
    """Check if all required dependencies are installed."""
    print("Checking dependencies...")

    required_packages = [
        'anthropic',
        'requests',
        'bs4',
        'lxml',
        'notion_client',
        'dotenv',
        'yaml',
        'loguru'
    ]

    missing = []

    for package in required_packages:
        try:
            __import__(package)
            print(f"  ✅ {package}")
        except ImportError:
            print(f"  ❌ {package} - NOT INSTALLED")
            missing.append(package)

    if missing:
        print(f"\n❌ Missing packages: {', '.join(missing)}")
        print("Run: pip install -r requirements.txt")
        return False

    print("✅ All dependencies installed\n")
    return True


def check_file_structure():
    """Check if all required files exist."""
    print("Checking file structure...")

    required_files = [
        'requirements.txt',
        '.env.example',
        'config/config.yaml',
        'config/prompts.yaml',
        'main.py',
        'src/__init__.py',
        'src/utils/__init__.py',
        'src/utils/config.py',
        'src/utils/logger.py',
        'src/analyzers/__init__.py',
        'src/analyzers/claude_client.py',
        'src/analyzers/content_analyzer.py',
        'src/crawlers/__init__.py',
        'src/crawlers/base.py',
        'src/crawlers/zhihu.py',
        'src/crawlers/weibo.py',
        'src/knowledge/__init__.py',
        'src/knowledge/notion_client.py',
        'src/creators/__init__.py',
        'src/creators/content_creator.py',
        'src/publishers/__init__.py',
        'src/publishers/publisher.py',
        'src/publishers/review.py',
        'src/publishers/file_publisher.py'
    ]

    missing = []

    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"  ✅ {file_path}")
        else:
            print(f"  ❌ {file_path} - NOT FOUND")
            missing.append(file_path)

    if missing:
        print(f"\n❌ Missing files: {len(missing)}")
        return False

    print("✅ All required files exist\n")
    return True


def check_imports():
    """Check if all modules can be imported."""
    print("Checking module imports...")

    try:
        print("  Importing utils...")
        from src.utils.config import Config
        from src.utils.logger import logger
        print("  ✅ utils")

        print("  Importing analyzers...")
        from src.analyzers.claude_client import ClaudeClient
        from src.analyzers.content_analyzer import ContentAnalyzer
        print("  ✅ analyzers")

        print("  Importing crawlers...")
        from src.crawlers.base import BaseCrawler
        from src.crawlers.zhihu import ZhihuCrawler
        from src.crawlers.weibo import WeiboCrawler
        print("  ✅ crawlers")

        print("  Importing knowledge...")
        from src.knowledge.notion_client import NotionKnowledgeBase
        print("  ✅ knowledge")

        print("  Importing creators...")
        from src.creators.content_creator import ContentCreator
        print("  ✅ creators")

        print("  Importing publishers...")
        from src.publishers.publisher import BasePublisher, PublishStatus
        from src.publishers.review import ContentReview
        from src.publishers.file_publisher import FilePublisher
        print("  ✅ publishers")

        print("\n✅ All modules imported successfully\n")
        return True

    except Exception as e:
        print(f"\n❌ Import error: {e}\n")
        return False


def check_configuration():
    """Check if configuration files are valid."""
    print("Checking configuration...")

    try:
        from src.utils.config import Config

        # Try to load config
        config = Config()
        print("  ✅ config.yaml loaded")

        # Check if .env exists
        if os.path.exists('.env'):
            print("  ✅ .env file exists")
        else:
            print("  ⚠️  .env file not found (copy from .env.example)")

        print("\n✅ Configuration OK\n")
        return True

    except Exception as e:
        print(f"\n❌ Configuration error: {e}\n")
        return False


def test_component_initialization():
    """Test if core components can be initialized."""
    print("Testing component initialization...")

    try:
        from src.utils.config import Config
        from src.analyzers.content_analyzer import ContentAnalyzer
        from src.publishers.file_publisher import FilePublisher

        config = Config()
        print("  ✅ Config initialized")

        analyzer = ContentAnalyzer(config)
        print("  ✅ ContentAnalyzer initialized")

        publisher = FilePublisher({'output_dir': 'data/test'})
        print("  ✅ FilePublisher initialized")

        print("\n✅ Component initialization OK\n")
        return True

    except Exception as e:
        print(f"\n❌ Initialization error: {e}\n")
        return False


def main():
    """Run all verification checks."""
    print("=" * 80)
    print("SYSTEM VERIFICATION")
    print("=" * 80)
    print()

    results = []

    # Run checks
    results.append(("Dependencies", check_dependencies()))
    results.append(("File Structure", check_file_structure()))
    results.append(("Module Imports", check_imports()))
    results.append(("Configuration", check_configuration()))
    results.append(("Component Init", test_component_initialization()))

    # Summary
    print("=" * 80)
    print("VERIFICATION SUMMARY")
    print("=" * 80)

    passed = sum(1 for _, result in results if result)
    total = len(results)

    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {name}")

    print()
    print(f"Result: {passed}/{total} checks passed")

    if passed == total:
        print("\n🎉 System verification complete! All checks passed.")
        print("\nNext steps:")
        print("1. Copy .env.example to .env and add your API keys")
        print("2. Create Notion database (see README.md)")
        print("3. Run: python main.py --crawl-only --platforms zhihu --limit 3")
        return 0
    else:
        print(f"\n⚠️  {total - passed} check(s) failed. Please fix the issues above.")
        return 1


if __name__ == '__main__':
    sys.exit(main())
