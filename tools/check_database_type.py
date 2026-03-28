#!/usr/bin/env python3
"""
检查数据库的详细信息和类型
"""
from src.utils.config import Config
from notion_client import Client
import json


def check_database_details():
    """检查数据库详细信息"""
    print("=" * 80)
    print("🔍 数据库详细信息检查")
    print("=" * 80)
    print()

    try:
        config = Config()
        api_key = config.get('notion.api_key')
        database_id = config.get('notion.database_id')

        client = Client(auth=api_key)

        print("📊 获取完整数据库信息...")
        database = client.databases.retrieve(database_id=database_id)

        print("✅ 成功获取数据库信息")
        print()

        # 基本信息
        print("📋 基本信息:")
        print(f"   ID: {database.get('id')}")
        print(f"   Object: {database.get('object')}")

        title_data = database.get('title', [])
        if title_data and len(title_data) > 0:
            title = title_data[0].get('plain_text', 'Untitled')
            print(f"   Title: {title}")

        description = database.get('description', {})
        if description:
            print(f"   Description: {description}")

        print()

        # 属性
        properties = database.get('properties', {})
        print(f"📋 属性数量: {len(properties)}")
        print()

        if len(properties) == 0:
            print("❌ 数据库没有任何属性")
            print()
            print("这意味着:")
            print("   1. Notion API 严重缓存（最可能）")
            print("   2. 数据库类型不正确")
            print("   3. Integration 权限问题")
            print()
        else:
            print("✅ 找到属性:")
            for prop_name, prop_info in properties.items():
                prop_type = prop_info.get('type', 'unknown')
                print(f"   • {prop_name} ({prop_type})")

        print()

        # 其他重要信息
        print("🔧 其他信息:")

        # 检查是否为 inline database
        is_inline = database.get('is_inline', False)
        print(f"   Is Inline: {is_inline}")

        # 检查 archive
        is_archived = database.get('archived', False)
        print(f"   Is Archived: {is_archived}")

        # 检查 parent
        parent = database.get('parent', {})
        parent_type = parent.get('type', 'unknown')
        print(f"   Parent Type: {parent_type}")

        if parent_type == 'workspace':
            print("   ⚠️  数据库在 workspace 级别（可能需要移动到页面）")
        elif parent_type == 'page_id':
            page_id = parent.get('page_id', '')
            print(f"   ✅ 数据库在页面中: {page_id}")

        print()

        # 完整的 JSON（用于调试）
        print("💾 完整数据库信息（JSON）:")
        print("=" * 80)
        print(json.dumps(database, indent=2, ensure_ascii=False))
        print("=" * 80)

        return len(properties) > 0

    except Exception as e:
        print(f"❌ 检查失败: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == '__main__':
    check_database_details()
