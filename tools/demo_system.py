#!/usr/bin/env python3
"""
系统演示 - 展示主要功能（跳过 Notion）
"""
import json
from datetime import datetime


def demo_system():
    """演示系统的核心功能"""
    print("=" * 80)
    print("🎥 内容分析与生成系统演示")
    print("=" * 80)
    print()

    try:
        from src.utils.config import Config
        from src.analyzers.content_analyzer import ContentAnalyzer
        from src.publishers.file_publisher import FilePublisher

        # 1. 初始化
        print("🚀 初始化系统...")
        config = Config()
        analyzer = ContentAnalyzer(config)
        print("✅ 系统初始化完成\n")

        # 2. 演示文章
        demo_article = {
            'platform': 'zhihu',
            'title': '为什么越来越多人选择远程工作？',
            'content': '远程工作正在成为新趋势。优点：1. 时间灵活 2. 减少通勤 3. 工作生活平衡 4. 全球化机会。挑战：1. 自律要求高 2. 沟通成本 3. 孤独感。适合人群：独立工作者、数字化人才、自由职业者。未来趋势：混合办公将成为主流。',
            'url': 'https://zhihu.com/question/remote-work',
            'metrics': {'views': 120000, 'votes': 6000},
            'tags': ['远程工作', '职业发展', '工作方式'],
            'collected_at': datetime.now().isoformat()
        }

        print("📝 演示文章:")
        print(f"   标题: {demo_article['title']}")
        print(f"   内容: {demo_article['content'][:100]}...")
        print()

        # 3. 分析内容
        print("🧠 AI 分析中...")
        analyses = analyzer.analyze_articles([demo_article], max_workers=1)

        if analyses:
            analysis = analyses[0]
            result = analysis['analysis']

            print("✅ 分析完成!\n")
            print("📊 分析结果:")
            print(f"   成功分数: {result.get('success_score', 'N/A')}/10")
            print(f"   标题结构: {result.get('title_analysis', {}).get('structure', 'N/A')}")
            print(f"   情感触发: {result.get('title_analysis', {}).get('emotional_trigger', 'N/A')}")
            print(f"   关键词: {', '.join(result.get('title_analysis', {}).get('keywords', []))}")
            print(f"   主要情感: {', '.join(result.get('emotional_value', {}).get('primary_emotions', []))}")
            print(f"   情感强度: {result.get('emotional_value', {}).get('emotional_intensity', 'N/A')}")
            print(f"   标签: {', '.join(result.get('key_tags', []))}")
            print(f"   成功原因: {', '.join(result.get('success_reasons', [])[:3])}")
            print()

            # 4. 生成新内容
            print("✨ 基于分析生成新内容...")
            analysis_summary = analyzer.create_analysis_summary(analyses)

            generated = analyzer.ai_client.generate_content(
                analysis_summary=analysis_summary,
                reference_count=1
            )

            print("✅ 内容生成完成!\n")
            print("📝 生成的新文章:")
            print(f"   标题: {generated.get('title', 'Untitled')}")
            print(f"   内容: {generated.get('content', '')[:200]}...")
            print(f"   标签: {', '.join(generated.get('tags', []))}")
            print()

            # 5. 保存结果
            print("💾 保存生成的内容...")

            # 创建正确的结构
            content_data = {
                'title': generated.get('title', 'Untitled'),
                'content': generated.get('content', ''),
                'tags': generated.get('tags', []),
                'rationale': generated.get('rationale', {})
            }

            publisher = FilePublisher({'output_dir': 'data/generated', 'format': 'both'})
            result = publisher.publish(content_data)

            if result['status'].value == 'published':
                files = result['metadata'].get('files', [])
                print(f"✅ 成功保存到文件:")
                for file_path in files:
                    print(f"   📄 {file_path}")
                print()

                # 显示 Markdown 内容
                md_file = [f for f in files if f.endswith('.md')][0]
                print(f"📄 Markdown 文件预览 ({md_file}):")
                print("-" * 60)
                with open(md_file, 'r', encoding='utf-8') as f:
                    print(f.read())
                print("-" * 60)

            return True

    except Exception as e:
        print(f"❌ 演示失败: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """运行系统演示"""
    print()
    success = demo_system()

    print()
    print("=" * 80)
    if success:
        print("🎉 演示完成！系统核心功能正常工作")
        print()
        print("✨ 主要功能:")
        print("   ✅ 智谱 AI 内容分析")
        print("   ✅ 成功因素识别")
        print("   ✅ 基于模式生成新内容")
        print("   ✅ 导出 Markdown + JSON")
        print()
        print("📚 下一步:")
        print("   1. 设置 Notion 数据库属性 (参考 notion_setup_guide.md)")
        print("   2. 运行: python3 main.py --analyze-only --platforms zhihu --limit 2")
        print("   3. 查看生成的文件: ls -lh data/generated/")
    else:
        print("❌ 演示失败")
    print("=" * 80)

    return 0 if success else 1


if __name__ == '__main__':
    import sys
    sys.exit(main())
