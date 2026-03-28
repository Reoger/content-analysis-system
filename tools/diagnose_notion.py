#!/usr/bin/env python3
"""
Notion 数据库诊断工具
"""
import sys


def diagnose_notion_database():
    """诊断 Notion 数据库配置"""
    print("=" * 80)
    print("🔍 NOTION 数据库诊断")
    print("=" * 80)
    print()

    try:
        from src.utils.config import Config
        from notion_client import Client

        # 初始化
        config = Config()
        api_key = config.get('notion.api_key')
        database_id = config.get('notion.database_id')

        print(f"📋 配置信息:")
        print(f"   API Key: {api_key[:20]}..." if api_key else "   API Key: 未配置")
        print(f"   Database ID: {database_id}")
        print()

        # 创建 Notion 客户端
        client = Client(auth=api_key)

        # 获取数据库信息
        print("🔍 检查数据库访问权限...")
        try:
            database = client.databases.retrieve(database_id=database_id)
            print("✅ 数据库访问成功")
            print()

            # 检查数据库属性
            print("📊 当前数据库属性: " ,database)
            properties = database.get('properties', {})

            if not properties:
                print("   ⚠️  数据库没有属性")
            else:
                for prop_name, prop_info in properties.items():
                    prop_type = prop_info.get('type', 'unknown')
                    print(f"   ✓ {prop_name} ({prop_type})")
            print()

            # 检查必需的属性
            required_properties = {
                'Title': 'title',
                'Platform': 'select',
                'URL': 'url',
                'Title Analysis': 'text',
                'Content Structure': 'text',
                'Emotional Value': 'multi_select',
                'Tags': 'multi_select',
                'Success Score': 'number',
                'Target Audience': 'text',
                'Collected At': 'date'
            }

            print("🎯 检查必需属性:")
            missing = []
            for prop_name, prop_type in required_properties.items():
                if prop_name in properties:
                    actual_type = properties[prop_name].get('type', 'unknown')
                    status = "✅" if actual_type == prop_type else "⚠️"
                    print(f"   {status} {prop_name} - 需要: {prop_type}, 实际: {actual_type}")
                else:
                    print(f"   ❌ {prop_name} - 缺失 (需要类型: {prop_type})")
                    missing.append((prop_name, prop_type))
            print()

            if missing:
                print("📝 需要添加的属性:")
                for prop_name, prop_type in missing:
                    print(f"   • {prop_name} ({prop_type})")
                print()
                print("🔧 修复步骤:")
                print("   1. 打开数据库: https://www.notion.so/" + database_id)
                print("   2. 点击表格右上角的 'Properties'")
                print("   3. 逐一添加上述缺失的属性")
                print("   4. 注意类型必须完全匹配")
                print()

            # 尝试创建测试条目
            if not missing:
                print("🧪 测试创建数据库条目...")
                try:
                    # 准备测试数据
                    test_properties = {
                        'Title': {
                            'title': [
                                {
                                    'text': {
                                        'content': '测试文章'
                                    }
                                }
                            ]
                        },
                        'Platform': {
                            'select': {
                                'name': 'Zhihu'
                            }
                        },
                        'URL': {
                            'url': 'https://test.com'
                        },
                        'Success Score': {
                            'number': 8
                        }
                    }

                    # 创建测试页面
                    test_page = client.pages.create(
                        parent={'database_id': database_id},
                        properties=test_properties
                    )

                    print("✅ 成功创建测试条目!")
                    print(f"   Page ID: {test_page.get('id')}")
                    print()

                    # 清理测试条目
                    print("🧹 清理测试条目...")
                    try:
                        # Notion 不支持通过 API 删除数据库条目，只能归档
                        client.pages.update(page_id=test_page.get('id'), archived=True)
                        print("✅ 测试条目已归档")
                    except:
                        print("⚠️  无法归档测试条目（请手动删除）")

                except Exception as e:
                    print(f"❌ 创建测试条目失败: {e}")

            return len(missing) == 0

        except Exception as e:
            print(f"❌ 数据库访问失败: {e}")
            print()
            print("🔧 可能的原因:")
            print("   1. Integration 没有添加到数据库")
            print("   2. Database ID 不正确")
            print("   3. API Key 无效")
            print()
            print("修复步骤:")
            print("   1. 打开数据库页面")
            print("   2. 点击右上角 '...'")
            print("   3. 选择 'Add connections'")
            print("   4. 找到并选择 'Content Analysis System'")
            print()

            return False

    except Exception as e:
        print(f"❌ 诊断失败: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """运行诊断"""
    success = diagnose_notion_database()

    print("=" * 80)
    if success:
        print("✅ Notion 数据库配置正确!")
        print()
        print("现在可以运行完整流程:")
        print("   python3 main.py --full-pipeline")
    else:
        print("⚠️  Notion 数据库需要配置")
        print()
        print("请按照上面的指示修复问题")
        print("修复后重新运行: python3 diagnose_notion.py")
    print("=" * 80)

    return 0 if success else 1


if __name__ == '__main__':
    sys.exit(main())
