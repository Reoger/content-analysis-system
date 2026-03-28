#!/usr/bin/env python3
"""
检查 Integration 信息
"""
from src.utils.config import Config
from notion_client import Client


def check_integration_info():
    """检查当前 API Key 对应的 Integration 信息"""
    print("=" * 80)
    print("🔍 检查 Integration 信息")
    print("=" * 80)
    print()

    try:
        config = Config()
        api_key = config.get('notion.api_key')
        database_id = config.get('notion.database_id')

        print("📋 配置信息:")
        print(f"   API Key: {api_key[:30]}...")
        print(f"   Database ID: {database_id}")
        print()

        # Notion API 不提供直接查询 Integration 名称的接口
        # 但我们可以通过测试访问来推断

        client = Client(auth=api_key)

        # 测试访问配置的数据库
        print("🔍 测试访问配置的数据库...")
        try:
            database = client.databases.retrieve(database_id=database_id)
            properties = database.get('properties', {})

            if len(properties) > 0:
                print("✅ 可以访问并看到属性!")
                return True
            else:
                print("⚠️  可以访问但看不到属性")
                print()
                print("这说明 Integration 可能已经连接，但 API 缓存未更新")
                return False
        except Exception as e:
            print(f"❌ 无法访问: {e}")
            print()
            print("这可能说明 Integration 没有连接到这个数据库")
            return False

    except Exception as e:
        print(f"❌ 检查失败: {e}")
        return False


def main():
    """主程序"""
    print()
    print("🔧 Integration 配置检查")
    print()
    print("请确认以下事项:")
    print()
    print("1. 在 Notion 中打开数据库")
    print("2. 点击右上角 '...'")
    print("3. 点击 'Add connections'")
    print("4. 查看显示的 Integration 名称")
    print()
    print("请记下显示的 Integration 名称，然后按 Enter 继续...")
    input()

    print()
    check_integration_info()

    print()
    print("=" * 80)
    print("💡 建议")
    print("=" * 80)
    print()
    print("如果还是看不到属性，请尝试:")
    print()
    print("1. 等待 10 分钟让 Notion API 更新")
    print("2. 确认 Integration 名称正确")
    print("3. 尝试移除连接后重新添加")
    print("4. 确认数据库 ID 正确:")
    print(f"   {database_id}")
    print()


if __name__ == '__main__':
    main()
