#!/usr/bin/env python3
"""
在数据库中创建一个测试页面
"""
from src.utils.config import Config
from notion_client import Client
import json


def create_test_page():
    """创建测试页面"""
    print("=" * 80)
    print("📝 创建测试页面")
    print("=" * 80)
    print()

    try:
        config = Config()
        api_key = config.get('notion.api_key')
        database_id = config.get('notion.database_id')

        client = Client(auth=api_key)

        print("🔍 尝试创建测试页面...")
        print()

        # 首先检查数据库结构
        print("1️⃣ 检查数据库结构...")
        database = client.databases.retrieve(database_id=database_id)
        properties = database.get('properties', {})

        print(f"   API 能看到的属性数量: {len(properties)}")
        print()

        if len(properties) == 0:
            print("   ⚠️  数据库没有属性，尝试使用最小配置创建页面...")
            print()

            # 尝试只使用标题创建页面
            try:
                test_data = {
                    "parent": {"database_id": database_id},
                    "properties": {
                        "Name": {  # 尝试使用 Name 而不是 Title
                            "title": [
                                {
                                    "text": {
                                        "content": "测试文章 - 远程工作的趋势"
                                    }
                                }
                            ]
                        }
                    }
                }

                page = client.pages.create(**test_data)
                print("   ✅ 使用 Name 属性成功创建页面!")
                print(f"   Page ID: {page.get('id')}")
                print()

                return page

            except Exception as e:
                print(f"   ❌ 使用 Name 失败: {e}")
                print()

                # 尝试直接创建，不指定属性类型
                try:
                    test_data = {
                        "parent": {"database_id": database_id},
                        "properties": {}
                    }

                    page = client.pages.create(**test_data)
                    print("   ✅ 使用空属性成功创建页面!")
                    print(f"   Page ID: {page.get('id')}")
                    print()

                    return page

                except Exception as e2:
                    print(f"   ❌ 使用空属性也失败: {e2}")
                    return None
        else:
            print("   ✅ 数据库有属性，尝试创建完整页面...")
            print()
            print("   可用属性:")
            for prop_name, prop_info in properties.items():
                prop_type = prop_info.get('type', 'unknown')
                print(f"      • {prop_name} ({prop_type})")
            print()

            # 尝试使用第一个属性创建页面
            first_prop_name = list(properties.keys())[0]
            first_prop_type = properties[first_prop_name].get('type', 'unknown')

            test_data = {
                "parent": {"database_id": database_id},
                "properties": {}
            }

            # 根据类型设置值
            if first_prop_type == 'title':
                test_data["properties"][first_prop_name] = {
                    "title": [
                        {
                            "text": {
                                "content": "测试文章 - 远程工作的趋势"
                            }
                        }
                    ]
                }
            elif first_prop_type == 'text':
                test_data["properties"][first_prop_name] = {
                    "text": [
                        {
                            "text": {
                                "content": "这是测试内容"
                            }
                        }
                    ]
                }

            try:
                page = client.pages.create(**test_data)
                print(f"   ✅ 使用 {first_prop_name} 属性成功创建页面!")
                print(f"   Page ID: {page.get('id')}")
                print()

                return page

            except Exception as e:
                print(f"   ❌ 创建失败: {e}")
                return None

    except Exception as e:
        print(f"❌ 创建失败: {e}")
        import traceback
        traceback.print_exc()
        return None


if __name__ == '__main__':
    page = create_test_page()

    if page:
        print("=" * 80)
        print("🎉 成功创建测试页面!")
        print("=" * 80)
        print()
        print("📝 请在 Notion 中检查这个页面，然后重新运行:")
        print("   python3 test_query_pages.py")
    else:
        print("=" * 80)
        print("❌ 创建失败")
        print("=" * 80)
        print()
        print("请手动在 Notion 中创建一个测试页面，填入一些数据")
