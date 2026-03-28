#!/usr/bin/env python3
"""
Notion 权限和配置检查工具
"""
import sys
import time


def check_notion_permissions():
    """检查 Notion 权限和配置"""
    print("=" * 80)
    print("🔍 NOTION 权限和配置检查")
    print("=" * 80)
    print()

    try:
        from src.utils.config import Config
        from notion_client import Client

        # 初始化
        config = Config()
        api_key = config.get('notion.api_key')
        database_id = config.get('notion.database_id')

        print(f"📋 当前配置:")
        print(f"   Database ID: {database_id}")
        print(f"   完整 URL: https://www.notion.so/{database_id.replace('-', '')}")
        print()

        # 创建客户端
        client = Client(auth=api_key)

        # 获取数据库信息
        print("🔍 检查数据库状态...")
        database = client.databases.retrieve(database_id=database_id)

        # 检查标题
        title_data = database.get('title', [])
        if title_data and len(title_data) > 0:
            title = title_data[0].get('plain_text', 'Untitled')
        else:
            title = 'Untitled'

        print(f"✅ 数据库标题: {title}")
        print()

        # 检查属性
        properties = database.get('properties', {})
        print(f"📋 属性数量: {len(properties)}")
        print()

        if len(properties) == 0:
            print("❌ 问题: API 无法看到任何属性")
            print()
            print("🔧 可能的原因:")
            print("   1. Integration 没有正确添加到数据库")
            print("   2. Notion API 缓存问题")
            print("   3. 权限设置不正确")
            print()
            print("📝 解决步骤:")
            print()
            print("   步骤 1: 检查 Integration 权限")
            print("   - 打开数据库页面")
            print("   - 点击右上角 '...'")
            print("   - 选择 'Add connections'")
            print("   - 确保勾选了你的 Integration")
            print()
            print("   步骤 2: 等待 Notion 更新")
            print("   - Notion API 有时需要几分钟来更新")
            print("   - 请等待 2-3 分钟后重试")
            print()
            print("   步骤 3: 重新验证")
            print("   - 等待后重新运行: python3 diagnose_notion.py")
            print()

        else:
            print("✅ 找到属性:")
            for prop_name, prop_info in properties.items():
                prop_type = prop_info.get('type', 'unknown')
                print(f"   • {prop_name} ({prop_type})")
            print()

            # 检查必需属性
            required = ['Title', 'Platform', 'URL', 'Success Score']
            missing = [p for p in required if p not in properties]

            if missing:
                print(f"⚠️  缺少必需属性: {', '.join(missing)}")
            else:
                print("✅ 所有必需属性都存在")

        print()
        print("=" * 80)
        print("💡 建议")
        print("=" * 80)
        print()
        print("1. 确保你在编辑正确的数据库")
        print("   检查浏览器地址栏中的 ID 是否与配置一致")
        print()
        print("2. 检查 Integration 权限")
        print("   数据库 → ... → Add connections → 勾选 Integration")
        print()
        print("3. 等待几分钟让 Notion 更新 API")
        print("   然后重新运行检查")
        print()

        return len(properties) > 0

    except Exception as e:
        print(f"❌ 检查失败: {e}")
        return False


def main():
    """运行检查"""
    print()
    print("⚠️  重要提示:")
    print("从你的截图看，你已经创建了属性，但 API 无法看到。")
    print("这通常是权限或缓存问题。")
    print()
    print("请按以下步骤操作:")
    print("1. 打开数据库页面")
    print("2. 点击右上角 '...'")
    print("3. 选择 'Add connections'")
    print("4. 确保勾选 'Content Analysis System'")
    print("5. 等待 2-3 分钟")
    print("6. 重新运行: python3 diagnose_notion.py")
    print()
    print("=" * 80)
    print()

    success = check_notion_permissions()

    if success:
        print("✅ 权限正确，API 可以看到属性")
    else:
        print("❌ 权限或缓存问题，请按上述步骤操作")

    return 0 if success else 1


if __name__ == '__main__':
    sys.exit(main())
