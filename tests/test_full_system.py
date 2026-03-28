#!/usr/bin/env python3
"""
完整系统测试 - 端到端测试所有功能
"""
import json
from datetime import datetime


def test_full_system():
    """测试完整的系统流程"""
    print("=" * 80)
    print("🚀 完整系统测试")
    print("=" * 80)
    print()

    try:
        from src.utils.config import Config
        from src.analyzers.content_analyzer import ContentAnalyzer
        from src.knowledge.notion_client import NotionKnowledgeBase
        from src.creators.content_creator import ContentCreator
        from src.publishers.file_publisher import FilePublisher
        from src.publishers.review import ContentReview

        # 1. 测试配置
        print("1️⃣  测试配置...")
        config = Config()
        print(f"   ✅ AI Provider: {config.get('ai_provider')}")
        print(f"   ✅ Notion Database: {config.get('notion.database_id')}")
        print()

        # 2. 准备测试数据
        print("2️⃣  准备测试数据...")
        test_articles = [
            {
                'platform': 'zhihu',
                'title': '为什么很多人选择离开一线城市？',
                'content': '近年来，越来越多的人选择离开一线城市，回到二三线城市发展。这个现象背后有多重原因：1. 高房价压力大 2. 生活成本高 3. 工作压力大 4. 想要更好的生活质量。二三线城市发展机会增多，生活节奏相对较慢，适合长期发展。',
                'url': 'https://zhihu.com/question/city-choice',
                'metrics': {'views': 80000, 'votes': 4000},
                'tags': ['城市选择', '生活', '职业发展'],
                'collected_at': datetime.now().isoformat()
            }
        ]
        print(f"   ✅ 准备了 {len(test_articles)} 篇测试文章")
        print()

        # 3. 初始化组件
        print("3️⃣  初始化系统组件...")
        analyzer = ContentAnalyzer(config)
        notion = NotionKnowledgeBase(config)
        creator = ContentCreator(config, notion_client=notion, analyzer=analyzer)
        publisher = FilePublisher({'output_dir': 'data/generated', 'format': 'both'})
        review = ContentReview(require_approval=False)
        print("   ✅ 所有组件初始化完成")
        print()

        # 4. 分析内容
        print("4️⃣  分析内容 (使用智谱 AI)...")
        analyses = analyzer.analyze_articles(test_articles, max_workers=1)

        for analysis in analyses:
            result = analysis['analysis']
            print(f"   ✅ 分析完成")
            print(f"      标题: {analysis['article']['title']}")
            print(f"      成功分数: {result.get('success_score', 'N/A')}/10")
            print(f"      情感价值: {', '.join(result.get('emotional_value', {}).get('primary_emotions', []))}")
            print(f"      标签: {', '.join(result.get('key_tags', []))}")
        print()

        if not analyses:
            print("   ❌ 分析失败，无法继续")
            return False

        # 5. 存储到 Notion
        print("5️⃣  存储分析结果到 Notion...")
        try:
            page_ids = notion.insert_batch_analyses(analyses, delay=0.5)
            if page_ids:
                print(f"   ✅ 成功存储 {len(page_ids)} 条分析到 Notion")
            else:
                print("   ⚠️  Notion 存储失败（可能是数据库权限问题）")
        except Exception as e:
            print(f"   ⚠️  Notion 存储出错: {e}")
        print()

        # 6. 生成新内容
        print("6️⃣  基于分析生成新内容...")
        analysis_summary = analyzer.create_analysis_summary(analyses)

        generated = []
        for i in range(1):
            try:
                print(f"   生成文章 {i + 1}/1...")
                result = analyzer.ai_client.generate_content(
                    analysis_summary=analysis_summary,
                    reference_count=len(analyses)
                )

                generated.append({
                    'content': result,
                    'references': analyses,
                    'generated_at': datetime.now().isoformat()
                })

                print(f"   ✅ 生成完成: {result.get('title', 'Untitled')}")

            except Exception as e:
                print(f"   ❌ 生成失败: {e}")
                continue
        print()

        if not generated:
            print("   ❌ 内容生成失败")
            return False

        # 7. 审核内容
        print("7️⃣  审核生成的内容...")
        approved = review.review_content(generated, edit_enabled=False)
        print(f"   ✅ 审核通过 {len(approved)} 篇文章")
        print()

        # 8. 发布内容
        print("8️⃣  发布内容...")
        publish_results = publisher.publish_batch(approved)
        published_count = sum(1 for r in publish_results if r['status'].value == 'published')
        print(f"   ✅ 成功发布 {published_count} 篇文章")
        print()

        # 9. 显示生成的文件
        if published_count > 0:
            print("9️⃣  生成的文件:")
            for result in publish_results:
                if result['status'].value == 'published':
                    for file_path in result['metadata'].get('files', []):
                        print(f"   📄 {file_path}")
            print()

        # 总结
        print("=" * 80)
        print("📊 测试总结")
        print("=" * 80)
        print(f"✅ 配置加载: 成功")
        print(f"✅ 内容分析: {len(analyses)} 篇")
        print(f"✅ Notion 存储: {len(page_ids) if 'page_ids' in locals() else 0} 条")
        print(f"✅ 内容生成: {len(generated)} 篇")
        print(f"✅ 内容审核: {len(approved)} 篇")
        print(f"✅ 内容发布: {published_count} 篇")
        print()

        return True

    except Exception as e:
        print(f"❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """运行完整系统测试"""
    success = test_full_system()

    if success:
        print("🎉 完整系统测试成功！")
        print()
        print("系统已就绪，你可以：")
        print("  1. 分析真实内容: python3 main.py --analyze-only --platforms zhihu --limit 2")
        print("  2. 生成新内容: python3 main.py --generate-only")
        print("  3. 完整流程: python3 main.py --full-pipeline")
        print("  4. 查看日志: tail -f logs/app.log")
        return 0
    else:
        print("❌ 系统测试失败，请检查错误信息")
        return 1


if __name__ == '__main__':
    import sys
    sys.exit(main())
