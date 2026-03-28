#!/usr/bin/env python3
"""
检查 Integration 可以访问的所有项目
"""
from src.utils.config import Config
from notion_client import Client


def check_accessible_items():
    """检查所有可访问的项目"""
    print("=" * 80)
    print("🔍 检查 Integration 可访问的所有项目")
    print("=" * 80)
    print()

    try:
        config = Config()
        api_key = config.get('notion.api_key')
        client = Client(auth=api_key)

        # 搜索所有内容
        print("🔍 搜索所有可访问的内容...")
        search = client.search()
        results = search.get('results', [])

        print(f"✅ 找到 {len(results)} 个可访问的项目")
        print()

        # 显示每个项目
        for i, item in enumerate(results, 1):
            item_type = item.get('object', 'unknown')
            item_id = item.get('id', '')

            print(f"{i}. 类型: {item_type}")
            print(f"   ID: {item_id}")

            if item_type == 'database':
                # 数据库
                title = item.get('title', [])
                title_text = title[0].get('plain_text', 'Untitled') if title else 'Untitled'
                print(f"   标题: {title_text}")
                print(f"   URL: https://www.notion.so/{item_id.replace('-', '')}")

                # 获取属性信息
                try:
                    db_detail = client.databases.retrieve(database_id=item_id)
                    properties = db_detail.get('properties', {})
                    print(f"   属性数量: {len(properties)}")
                    if len(properties) > 0:
                        print(f"   属性:")
                        for prop_name, prop_info in list(properties.items())[:3]:
                            prop_type = prop_info.get('type', 'unknown')
                            print(f"     • {prop_name} ({prop_type})")
                        if len(properties) > 3:
                            print(f"     ... 还有 {len(properties) - 3} 个")
                except Exception as e:
                    print(f"   ⚠️  无法获取详细信息: {e}")

            elif item_type == 'page':
                # 页面
                title = item.get('properties', {}).get('title', {})
                if isinstance(title, dict):
                    title_list = title.get('title', [])
                    title_text = title_list[0].get('plain_text', 'Untitled') if title_list else 'Untitled'
                else:
                    title_text = 'Untitled'
                print(f"   标题: {title_text}")
                print(f"   URL: https://www.notion.so/{item_id.replace('-', '')}")

            print()

        # 检查配置的数据库
        config_db_id = config.get('notion.database_id')
        print("=" * 80)
        print(f"📋 配置的数据库: {config_db_id}")
        print(f"   URL: https://www.notion.so/{config_db_id.replace('-', '')}")
        print()

        # 检查是否在列表中
        found = False
        for item in results:
            if item.get('id') == config_db_id:
                found = True
                print("✅ 配置的数据库在可访问列表中!")
                break

        if not found:
            print("❌ 配置的数据库不在可访问列表中!")
            print()
            print("🔧 解决方法:")
            print("   1. 在浏览器中打开: https://www.notion.so/331375c9d3b58046b664e9090b558ad0")
            print("   2. 点击右上角的 '...' (更多)")
            print("   3. 找到并点击 'Add connections' 或 '添加连接'")
            print("   4. 在列表中找到并勾选你的 Integration")
            print("   5. 等待 2-3 分钟")
            print("   6. 重新运行: python3 diagnose_notion.py")

        print()
        return found

    except Exception as e:
        print(f"❌ 检查失败: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == '__main__':
    check_accessible_items()
