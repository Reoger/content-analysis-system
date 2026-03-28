#!/usr/bin/env python3
"""
测试向数据库插入真实数据
"""
from src.utils.config import Config
from notion_client import Client


def test_insert_article():
    """测试插入文章数据"""
    print("=" * 80)
    print("📝 测试向数据库插入文章数据")
    print("=" * 80)
    print()

    try:
        config = Config()
        api_key = config.get('notion.api_key')
        database_id = config.get('notion.database_id')

        client = Client(auth=api_key)

        print("🔍 准备测试数据...")
        print()

        # 测试数据
        test_article = {
            "Title": "测试文章 - 为什么远程工作越来越流行",
            "Platform": "Zhihu",
            "URL": "https://zhihu.com/test",
            "Title Analysis": "标题使用了'为什么'疑问句，激发好奇心",
            "Content Structure": "开头：提出问题 -> 主体：分析原因 -> 结尾：总结趋势",
            "Emotional Value": ["好奇", "共鸣"],
            "Tags": ["远程工作", "职场趋势"],
            "Success Score": 8,
            "Target Audience": "职场人士、自由职业者",
            "Collected At": "2026-03-28"
        }

        print("📊 测试数据:")
        for key, value in test_article.items():
            print(f"   {key}: {value}")
        print()

        print("🔍 尝试创建数据库条目...")
        print()

        # 准备 Notion 格式的数据
        properties = {
            "Title": {
                "title": [
                    {
                        "text": {
                            "content": test_article["Title"]
                        }
                    }
                ]
            },
            "Platform": {
                "select": {
                    "name": test_article["Platform"]
                }
            },
            "URL": {
                "url": test_article["URL"]
            },
            "Title Analysis": {
                "rich_text": [
                    {
                        "text": {
                            "content": test_article["Title Analysis"]
                        }
                    }
                ]
            },
            "Content Structure": {
                "rich_text": [
                    {
                        "text": {
                            "content": test_article["Content Structure"]
                        }
                    }
                ]
            },
            "Emotional Value": {
                "multi_select": [
                    {"name": tag} for tag in test_article["Emotional Value"]
                ]
            },
            "Tags": {
                "multi_select": [
                    {"name": tag} for tag in test_article["Tags"]
                ]
            },
            "Success Score": {
                "number": test_article["Success Score"]
            },
            "Target Audience": {
                "rich_text": [
                    {
                        "text": {
                            "content": test_article["Target Audience"]
                        }
                    }
                ]
            },
            "Collected At": {
                "date": {
                    "start": test_article["Collected At"]
                }
            }
        }

        # 创建页面
        page = client.pages.create(
            parent={"database_id": database_id},
            properties=properties
        )

        print("✅ 成功创建文章条目!")
        print(f"   Page ID: {page.get('id')}")
        print()
        print("📝 请在 Notion 中查看这个条目，确认数据正确显示")
        print()
        print("=" * 80)
        print("🎉 成功！系统可以正常工作！")
        print("=" * 80)
        print()
        print("虽然数据库结构 API 看不到属性，但实际功能完全正常！")
        print("你现在可以运行完整的系统流程了:")
        print("   python3 main.py --full-pipeline")
        print()

        return True

    except Exception as e:
        print(f"❌ 插入失败: {e}")
        print()
        print("错误详情:")
        import traceback
        traceback.print_exc()
        print()
        print("可能的原因:")
        print("   1. 属性名称不完全匹配")
        print("   2. 属性类型不正确")
        print("   3. Multi-select 属性需要先预设选项")
        print()
        return False


if __name__ == '__main__':
    test_insert_article()
