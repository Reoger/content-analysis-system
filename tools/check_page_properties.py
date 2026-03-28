#!/usr/bin/env python3
"""
直接检查刚创建的页面
"""
from src.utils.config import Config
from notion_client import Client


def check_page_properties():
    """检查页面属性"""
    print("=" * 80)
    print("🔍 检查测试页面的属性")
    print("=" * 80)
    print()

    try:
        config = Config()
        api_key = config.get('notion.api_key')
        database_id = config.get('notion.database_id')

        client = Client(auth=api_key)

        # 刚创建的页面 ID
        page_id = "331375c9-d3b5-81b4-ae25-c6d5a753a748"

        print(f"📄 查询页面: {page_id}")
        print()

        # 获取页面信息
        page = client.pages.retrieve(page_id=page_id)

        print("✅ 成功获取页面信息")
        print()

        # 检查页面是否属于我们的数据库
        parent = page.get('parent', {})
        parent_db = parent.get('database_id', '')

        print(f"📋 页面所属数据库:")
        print(f"   {parent_db}")
        print()

        if parent_db == database_id:
            print("✅ 页面确实属于我们的数据库")
        else:
            print("❌ 页面不属于我们的数据库!")
            print(f"   配置的数据库: {database_id}")
            print(f"   页面所属数据库: {parent_db}")
        print()

        # 检查页面的属性
        properties = page.get('properties', {})
        print(f"📊 页面属性数量: {len(properties)}")
        print()

        if len(properties) > 0:
            print("✅ 找到属性:")
            for prop_name, prop_value in properties.items():
                prop_type = prop_value.get('type', 'unknown')
                print(f"   • {prop_name} ({prop_type})")

                # 显示属性值
                if prop_type == 'title':
                    title_data = prop_value.get('title', [])
                    if title_data:
                        title_text = title_data[0].get('plain_text', '')
                        print(f"     值: {title_text}")

            print()
            print("🎉 成功! API 可以看到页面属性!")
            print()
            print("这说明数据库结构是正常的，问题可能在于:")
            print("   1. 数据库结构 API 缓存问题")
            print("   2. 属性名称匹配问题")
        else:
            print("❌ 页面没有任何属性")
            print()
            print("这意味着页面是空的，或者数据库结构有问题")

        print()
        return len(properties) > 0

    except Exception as e:
        print(f"❌ 查询失败: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == '__main__':
    check_page_properties()
