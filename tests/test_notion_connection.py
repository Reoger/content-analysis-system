#!/usr/bin/env python3
"""
详细的 Notion 连接测试
"""
from src.utils.config import Config
from notion_client import Client


def test_notion_connection():
    """详细测试 Notion 连接"""
    print("=" * 80)
    print("🔍 Notion 连接详细测试")
    print("=" * 80)
    print()

    try:
        config = Config()
        api_key = config.get('notion.api_key')
        database_id = config.get('notion.database_id')

        print("📋 配置信息:")
        print(f"   API Key: {api_key}")
        print(f"   Database ID: {database_id}")
        print(f"   Database URL: https://www.notion.so/{database_id.replace('-', '')}")
        print()

        # 创建客户端
        client = Client(auth=api_key)

        # 测试 1: 访问数据库
        print("🧪 测试 1: 访问数据库")
        try:
            database = client.databases.retrieve(database_id=database_id)
            print("   ✅ 成功访问数据库")

            # 获取标题
            title_data = database.get('title', [])
            if title_data and len(title_data) > 0:
                title = title_data[0].get('plain_text', 'Untitled')
                print(f"   📊 数据库标题: '{title}'")

            # 获取属性
            properties = database.get('properties', {})
            print(f"   📋 API 看到的属性数量: {len(properties)}")

            if len(properties) > 0:
                print("   ✅ 找到属性:")
                for prop_name, prop_info in properties.items():
                    prop_type = prop_info.get('type', 'unknown')
                    print(f"      • {prop_name} ({prop_type})")
            else:
                print("   ❌ 没有找到任何属性")

        except Exception as e:
            print(f"   ❌ 访问失败: {e}")
            return False

        print()

        # 测试 2: 尝试创建一个测试页面
        print("🧪 测试 2: 尝试创建测试页面")
        try:
            # 使用最简单的属性
            test_properties = {
                "Title": {
                    "title": [
                        {
                            "text": {
                                "content": "测试页面 - 请删除"
                            }
                        }
                    ]
                }
            }

            test_page = client.pages.create(
                parent={"database_id": database_id},
                properties=test_properties
            )

            print("   ✅ 成功创建测试页面!")
            print(f"   📄 Page ID: {test_page.get('id')}")

            # 立即归档这个测试页面
            client.pages.update(page_id=test_page.get('id'), archived=True)
            print("   🗑️  测试页面已归档")

        except Exception as e:
            print(f"   ❌ 创建失败: {e}")
            print()
            print("   错误详情:")
            print(f"   {str(e)}")
            return False

        print()

        # 最终结论
        print("=" * 80)
        print("📊 测试结论")
        print("=" * 80)
        print()

        properties = database.get('properties', {})
        if len(properties) > 0:
            print("✅ Integration 正确连接!")
            print("   API 可以看到数据库属性，系统应该可以正常工作")
            print()
            print("🎉 你可以运行完整流程了:")
            print("   python3 main.py --full-pipeline")
            return True
        else:
            print("⚠️  Integration 连接有问题")
            print()
            print("虽然可以访问数据库，但看不到属性。")
            print("这通常意味着:")
            print()
            print("1. 你在 UI 中连接的 Integration 和 API Key 对应的不是同一个")
            print("   解决: 去 https://www.notion.so/my-integrations 查看")
            print("        确认哪个 Integration 对应这个 API Key:")
            print(f"        {api_key}")
            print()
            print("2. Notion API 严重的缓存延迟")
            print("   解决: 等待 15-30 分钟后重试")
            print()
            print("3. 数据库没有正确创建属性")
            print("   解决: 检查数据库是否真的有 10 个属性")
            print()

        return len(properties) > 0

    except Exception as e:
        print(f"❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == '__main__':
    test_notion_connection()
