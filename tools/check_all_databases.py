#!/usr/bin/env python3
"""
检查工作区中的所有数据库
"""
import sys
from src.utils.config import Config
from notion_client import Client


def check_all_databases():
    """检查所有可访问的数据库"""
    print("=" * 80)
    print("🔍 检查工作区中的所有数据库")
    print("=" * 80)
    print()

    try:
        config = Config()
        api_key = config.get('notion.api_key')
        client = Client(auth=api_key)

        # 搜索所有页面和数据库
        print("🔍 搜索所有内容...")
        search = client.search()

        # 过滤出数据库
        all_results = search.get('results', [])
        databases = [r for r in all_results if r.get('object') == 'database']
        print(f"✅ 找到 {len(databases)} 个数据库 (总共 {len(all_results)} 个项目)")
        print()

        # 显示每个数据库的详细信息
        for i, db in enumerate(databases, 1):
            db_id = db.get('id', '')
            db_title = db.get('title', [])
            title_text = db_title[0].get('plain_text', 'Untitled') if db_title else 'Untitled'

            print(f"{i}. {title_text}")
            print(f"   ID: {db_id}")
            print(f"   URL: https://www.notion.so/{db_id.replace('-', '')}")

            # 获取数据库详细信息
            try:
                db_detail = client.databases.retrieve(database_id=db_id)
                properties = db_detail.get('properties', {})
                print(f"   属性数量: {len(properties)}")

                if len(properties) > 0:
                    print(f"   属性列表:")
                    for prop_name, prop_info in list(properties.items())[:5]:
                        prop_type = prop_info.get('type', 'unknown')
                        print(f"     • {prop_name} ({prop_type})")
                    if len(properties) > 5:
                        print(f"     ... 还有 {len(properties) - 5} 个属性")
                else:
                    print(f"   ⚠️  此数据库没有属性")
            except Exception as e:
                print(f"   ⚠️  无法获取详细信息: {e}")

            print()

        # 检查配置的数据库 ID
        config_db_id = config.get('notion.database_id')
        print("=" * 80)
        print(f"📋 配置的数据库 ID: {config_db_id}")
        print(f"   URL: https://www.notion.so/{config_db_id.replace('-', '')}")
        print()

        # 检查配置的数据库是否在列表中
        config_db_found = False
        for db in databases:
            if db.get('id') == config_db_id:
                config_db_found = True
                db_title = db.get('title', [{}])[0].get('plain_text', 'Untitled')
                print(f"✅ 找到配置的数据库: '{db_title}'")

                # 获取详细信息
                db_detail = client.databases.retrieve(database_id=config_db_id)
                properties = db_detail.get('properties', {})
                print(f"   属性数量: {len(properties)}")

                if len(properties) == 0:
                    print(f"   ❌ 问题: 这个数据库没有任何属性!")
                    print()
                    print("   🔧 解决方法:")
                    print("   1. 在浏览器中打开这个数据库")
                    print("   2. 点击右上角 '...'")
                    print("   3. 点击 'Add connections'")
                    print("   4. 确保勾选了你的 Integration")
                    print("   5. 等待 2-3 分钟")
                    print("   6. 重新运行检查")
                else:
                    print(f"   ✅ 属性列表:")
                    for prop_name, prop_info in properties.items():
                        prop_type = prop_info.get('type', 'unknown')
                        print(f"     • {prop_name} ({prop_type})")

                break

        if not config_db_found:
            print(f"❌ 配置的数据库不在可访问列表中!")
            print()
            print("🔧 解决方法:")
            print("1. 从上面的列表中选择一个数据库")
            print("2. 更新 .env 文件中的 NOTION_DATABASE_ID")
            print("3. 或者给当前配置的数据库添加 Integration 权限")

        print()
        return config_db_found and len(client.databases.retrieve(database_id=config_db_id).get('properties', {})) > 0

    except Exception as e:
        print(f"❌ 检查失败: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """运行检查"""
    success = check_all_databases()

    print("=" * 80)
    if success:
        print("✅ 数据库配置正确!")
    else:
        print("❌ 数据库需要配置或修复")
    print("=" * 80)

    return 0 if success else 1


if __name__ == '__main__':
    sys.exit(main())
