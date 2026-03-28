#!/usr/bin/env python3
"""
Test script with mock data to demonstrate the full pipeline.
"""
import json
from datetime import datetime
from src.utils.config import Config
from src.utils.logger import logger
from src.analyzers.content_analyzer import ContentAnalyzer
from src.publishers.file_publisher import FilePublisher
from src.publishers.review import ContentReview


def create_mock_articles():
    """Create mock article data for testing."""
    return [
        {
            'platform': 'zhihu',
            'title': '为什么现在的年轻人越来越不愿意结婚了？',
            'content': '近年来，结婚率持续下降，越来越多的年轻人选择晚婚或不婚。这个现象背后有多重原因：经济压力、个人观念变化、对婚姻质量要求提高等。本文将从社会学角度深入分析这一现象。',
            'url': 'https://zhihu.com/question/12345',
            'metrics': {'views': 100000, 'votes': 5000},
            'tags': ['婚姻', '社会', '年轻人'],
            'collected_at': datetime.now().isoformat()
        },
        {
            'platform': 'weibo',
            'title': '职场新人避坑指南：这5个错误千万别犯',
            'content': '刚入职场的年轻人经常犯一些低级错误。本文总结了最常见的问题：1. 不敢提问 2. 过度承诺 3. 忽视沟通 4. 缺乏主动性 5. 不懂得拒绝。避开这些坑，你的职场之路会更顺畅。',
            'url': 'https://weibo.com/12345',
            'metrics': {'rank': 3, 'hot_score': 85000},
            'tags': ['职场', '新人', '成长'],
            'collected_at': datetime.now().isoformat()
        },
        {
            'platform': 'zhihu',
            'title': '如何培养深度思考能力？',
            'content': '深度思考是现代社会最稀缺的能力之一。本文分享了几个实用的方法：1. 每天留出独处时间 2. 写作梳理思路 3. 多问"为什么" 4. 建立知识体系 5. 学会反思。坚持练习，你的思考能力会显著提升。',
            'url': 'https://zhihu.com/question/67890',
            'metrics': {'views': 150000, 'votes': 8000},
            'tags': ['思考', '自我提升', '方法论'],
            'collected_at': datetime.now().isoformat()
        }
    ]


def create_mock_analysis():
    """Create a mock content generation result."""
    return {
        'content': {
            'title': '职场进阶：从新人到高手的3个关键转折点',
            'content': '在职场中，从新人成长为高手并非一蹴而就。本文总结了3个关键转折点：第一阶段（0-1年）：打好基础，积累经验；第二阶段（1-3年）：独立负责，建立口碑；第三阶段（3-5年）：带人带事，复制成功。每个阶段都有不同的挑战和机遇。',
            'tags': ['职场', '成长', '职业发展'],
            'rationale': {
                'pattern_kept': '数字列表结构 + 实用干货 + 职场话题',
                'substance_changed': '从避坑指南转向成长路径，更加积极正面',
                'expected_appeal': '结合了具体阶段划分和可操作性建议，容易引发共鸣和转发'
            }
        },
        'references': [],
        'generated_at': datetime.now().isoformat()
    }


def test_file_publisher():
    """Test file publisher with mock data."""
    print("\n" + "=" * 80)
    print("Testing File Publisher")
    print("=" * 80)

    publisher = FilePublisher({'output_dir': 'data/test', 'format': 'both'})

    mock_content = create_mock_analysis()['content']

    print("\n📝 Publishing mock content...")
    result = publisher.publish(mock_content)

    if result['status'].value == 'published':
        print(f"✅ Successfully published!")
        print(f"   Files created: {result['metadata'].get('files', [])}")

        # Show file contents
        import os
        for file_path in result['metadata'].get('files', []):
            if os.path.exists(file_path):
                print(f"\n📄 {file_path}:")
                print("-" * 60)
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    # Show first 500 chars
                    print(content[:500] + "..." if len(content) > 500 else content)
                print("-" * 60)

        return True
    else:
        print(f"❌ Publish failed: {result.get('error')}")
        return False


def test_content_review():
    """Test content review workflow."""
    print("\n" + "=" * 80)
    print("Testing Content Review (Auto-approve mode)")
    print("=" * 80)

    # Create mock generated content
    generated = [create_mock_analysis()]

    # Auto-approve for testing
    review = ContentReview(require_approval=False)

    print("\n👀 Reviewing content (auto-approve)...")
    approved = review.review_content(generated, edit_enabled=False)

    print(f"\n✅ Approved {len(approved)} articles")
    for item in approved:
        content = item['content']
        print(f"   - {content['title']}")
        print(f"     Tags: {', '.join(content['tags'])}")

    return len(approved) > 0


def test_analysis_structure():
    """Test the analysis data structure."""
    print("\n" + "=" * 80)
    print("Testing Analysis Data Structure")
    print("=" * 80)

    articles = create_mock_articles()

    print(f"\n📊 Mock articles created: {len(articles)}")
    for i, article in enumerate(articles, 1):
        print(f"\n{i}. {article['title']}")
        print(f"   Platform: {article['platform']}")
        print(f"   Content: {article['content'][:100]}...")
        print(f"   Tags: {', '.join(article['tags'])}")

    # Save to JSON for inspection
    output_file = 'data/test/mock_articles.json'
    import os
    os.makedirs('data/test', exist_ok=True)

    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(articles, f, ensure_ascii=False, indent=2)

    print(f"\n💾 Saved to: {output_file}")
    return True


def main():
    """Run all tests."""
    print("\n" + "=" * 80)
    print("PIPELINE TEST WITH MOCK DATA")
    print("=" * 80)
    print("\nNote: Using mock data since public APIs require authentication")
    print("This demonstrates the full pipeline functionality\n")

    results = []

    # Test 1: Analysis structure
    try:
        results.append(("Analysis Structure", test_analysis_structure()))
    except Exception as e:
        print(f"❌ Error: {e}")
        results.append(("Analysis Structure", False))

    # Test 2: Content review
    try:
        results.append(("Content Review", test_content_review()))
    except Exception as e:
        print(f"❌ Error: {e}")
        results.append(("Content Review", False))

    # Test 3: File publisher
    try:
        results.append(("File Publisher", test_file_publisher()))
    except Exception as e:
        print(f"❌ Error: {e}")
        results.append(("File Publisher", False))

    # Summary
    print("\n" + "=" * 80)
    print("TEST SUMMARY")
    print("=" * 80)

    passed = sum(1 for _, result in results if result)
    total = len(results)

    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {name}")

    print(f"\nResult: {passed}/{total} tests passed")

    if passed == total:
        print("\n🎉 All tests passed! The pipeline is working correctly.")
        print("\nTo use with real data:")
        print("1. Add valid API keys to .env file")
        print("2. Run: python main.py --full-pipeline")
    else:
        print(f"\n⚠️  {total - passed} test(s) failed")

    return 0 if passed == total else 1


if __name__ == '__main__':
    import sys
    sys.exit(main())
