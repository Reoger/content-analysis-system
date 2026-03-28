#!/usr/bin/env python3
"""
深度 Notion 数据库检查
"""
import sys


def deep_check_notion():
    """深度检查 Notion 数据库"""
    print("=" * 80)
    print("🔍 深度 NOTION 数据库检查")
    print("=" * 80)
    print()

    try:
        from src.utils.config import Config
        from notion_client import Client

        # 初始化
        config = Config()
        api_key = config.get('notion.api_key')
        database_id = config.get('notion.database_id')

        print(f"📋 连接信息:")
        print(f"   API Key: {api_key[:20]}...")
        print(f"   Database ID: {database_id}")
        print()

        # 创建客户端
        client = Client(auth=api_key)

        # 获取数据库信息
        print("🔍 获取数据库信息...")
        database = client.databases.retrieve(database_id=database_id)
        print("✅ 数据库连接成功")
        print()

        # 检查数据库类型
        print("📊 数据库基本信息:")
        print(f"   ID: {database.get('id')}")
        print(f"   Title: {database.get('title', [])[0] if database.get('title') else 'Untitled'}")
        print(f"   Description: {database.get('description', 'No description')}")
        print()

        # 检查属性
        properties = database.get('properties', {})
        print(f"📋 属性数量: {len(properties)}")
        print()

        if len(properties) == 0:
            print("❌ 问题确认: 数据库确实没有任何属性!")
            print()
            print("🔧 可能的原因:")
            print("   1. 你创建了一个空数据库")
            print("   2. 属性创建在了其他地方")
            print("   3. 数据库类型不对")
            print()
            print("📝 解决步骤:")
            print("   1. 确保你在这个页面: https://www.notion.so/331375c9d3b58046b664e9090b558ad0")
            print("   2. 这应该是一个 Table 类型的数据库")
            print("   3. 点击表格右上角的 'Properties'")
            print("   4. 点击 'New property' 添加属性")
            print()

        else:
            print("✅ 找到以下属性:")
            for prop_name, prop_info in properties.items():
                prop_type = prop_info.get('type', 'unknown')
                print(f"   • {prop_name} ({prop_type})")
            print()

        # 尝试搜索所有数据库
        print("🔍 搜索你的工作区中的所有数据库...")
        try:
            # 搜索用户可以访问的数据库
            search = client.search(filter={"property": "object", "value": "database"})
            databases = search.get('results', [])

            print(f"   找到 {len(databases)} 个数据库:")
            print()

            for i, db in enumerate(databases[:5], 1):
                db_id = db.get('id', '')
                db_title = db.get('title', [])
                title_text = db_title[0] if db_title else 'Untitled'
                print(f"   {i}. {title_text}")
                print(f"      ID: {db_id}")
                print(f"      URL: https://www.notion.so/{db_id.replace('-', '')}")
                print()

            if len(databases) > 5:
                print(f"   ... 还有 {len(databases) - 5} 个数据库")
                print()

        except Exception as e:
            print(f"   ⚠️  搜索失败: {e}")
            print()

        # 测试创建页面
        if len(properties) > 0:
            print("🧪 测试创建页面...")
            try:
                test_data = {
                    'Title': {
                        'title': [{'text': {'content': '测试'}}]
                    }
                }

                # 检查是否有 Title 属性
                if 'Title' in properties or 'Name' in properties or 'title' in [p.get('type') for p in properties.values()]:
                    print("   ✅ 找到标题属性，可以创建测试页面")
                else:
                    print("   ⚠️  没有找到标题属性")

            except Exception as e:
                print(f"   ❌ 测试失败: {e}")

        print()
        print("=" * 80)
        print("📋 诊断总结")
        print("=" * 80)
        print()

        if len(properties) == 0:
            print("❌ 数据库是空的，需要添加属性")
            print()
            print("请按照以下步骤操作:")
            print("1. 打开数据库，确认它是 Table 类型")
            print("2. 点击右上角 'Properties' → 'New property'")
            print("3. 添加至少一个 'Title' 属性")
            print("4. 然后重新运行检查")
            return False
        else:
            print("✅ 数据库有属性，但可能类型不匹配")
            print("请确保属性名和类型完全匹配要求")
            return True

    except Exception as e:
        print(f"❌ 检查失败: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """运行深度检查"""
    success = deep_check_notion()

    if success:
        print("\n✅ 数据库有属性，继续检查具体配置")
    else:
        print("\n❌ 数据库配置不正确，请按照说明修复")

    return 0 if success else 1


if __name__ == '__main__':
    sys.exit(main())
