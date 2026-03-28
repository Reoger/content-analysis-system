#!/usr/bin/env python3
"""
直接查询数据库中的页面，而不是数据库结构
"""
from src.utils.config import Config
from notion_client import Client


def test_query_pages():
    """测试查询数据库中的页面"""
    print("=" * 80)
    print("🔍 测试查询数据库中的页面")
    print("=" * 80)
    print()

    try:
        config = Config()
        api_key = config.get('notion.api_key')
        database_id = config.get('notion.database_id')

        client = Client(auth=api_key)

        print(f"📋 查询数据库: {database_id}")
        print()

        # 查询数据库中的页面
        print("🔍 查询页面...")
        # 使用搜索 API
        search = client.search()
        # 获取所有结果
        results = search.get('results', [])
        # 过滤出属于这个数据库的页面
        pages = [r for r in results if r.get('parent', {}).get('database_id') == database_id]
        print(f"✅ 找到 {len(pages)} 个页面")
        print()

        if len(pages) == 0:
            print("⚠️  数据库中没有页面")
            print("   请在 Notion 中手动创建一个测试页面")
            return False

        # 查看第一个页面的属性
        print("📄 查看第一个页面的详细信息:")
        page = pages[0]
        page_id = page.get('id')
        print(f"   Page ID: {page_id}")
        print()

        # 获取页面的属性
        properties = page.get('properties', {})
        print(f"   页面属性数量: {len(properties)}")
        print()

        if len(properties) > 0:
            print("   ✅ 找到属性:")
            for prop_name, prop_value in properties.items():
                prop_type = prop_value.get('type', 'unknown')
                print(f"      • {prop_name} ({prop_type})")

                # 显示属性值
                if prop_type == 'title':
                    title_data = prop_value.get('title', [])
                    if title_data:
                        title_text = title_data[0].get('plain_text', '')
                        print(f"        值: {title_text}")
                elif prop_type == 'select':
                    select_data = prop_value.get('select')
                    if select_data:
                        select_name = select_data.get('name', '')
                        print(f"        值: {select_name}")
                elif prop_type == 'url':
                    url_value = prop_value.get('url', '')
                    print(f"        值: {url_value}")
                elif prop_type == 'number':
                    number_value = prop_value.get('number')
                    print(f"        值: {number_value}")

            print()
            print("🎉 成功！API 可以看到页面属性！")
            print()
            print("这意味着:")
            print("   ✅ Integration 连接正常")
            print("   ✅ 数据库配置正确")
            print("   ✅ 可能之前数据库结构 API 有问题")
            print()
            print("📝 下一步:")
            print("   可以尝试运行完整流程:")
            print("   python3 main.py --full-pipeline")
            return True
        else:
            print("   ❌ 页面没有任何属性")
            print()
            print("这说明页面可能是空的，或者数据库结构有问题")
            return False

    except Exception as e:
        print(f"❌ 查询失败: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == '__main__':
    test_query_pages()
