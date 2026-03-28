#!/usr/bin/env python3
"""
验证 Integration 配置和等待 API 更新
"""
import time
from src.utils.config import Config
from notion_client import Client


def verify_integration():
    """验证 Integration 配置"""
    print("=" * 80)
    print("🔍 验证 Integration 配置")
    print("=" * 80)
    print()

    try:
        config = Config()
        api_key = config.get('notion.api_key')
        database_id = config.get('notion.database_id')

        print("📋 当前配置:")
        print(f"   API Key: {api_key[:30]}...")
        print(f"   Database ID: {database_id}")
        print(f"   Database URL: https://www.notion.so/{database_id.replace('-', '')}")
        print()

        # 创建客户端
        client = Client(auth=api_key)

        # 尝试访问数据库
        print("🔍 测试数据库访问...")
        try:
            database = client.databases.retrieve(database_id=database_id)
            print("✅ 可以访问数据库")
            print()

            # 获取数据库标题
            title_data = database.get('title', [])
            if title_data and len(title_data) > 0:
                title = title_data[0].get('plain_text', 'Untitled')
                print(f"📊 数据库标题: {title}")
            print()

            # 检查属性
            properties = database.get('properties', {})
            print(f"📋 API 能看到的属性数量: {len(properties)}")
            print()

            if len(properties) > 0:
                print("✅ 成功！API 可以看到属性了！")
                print()
                print("属性列表:")
                for prop_name, prop_info in properties.items():
                    prop_type = prop_info.get('type', 'unknown')
                    print(f"   • {prop_name} ({prop_type})")
                print()
                return True
            else:
                print("⚠️  API 还是看不到属性")
                print()
                print("🔧 可能的原因:")
                print("   1. Notion API 缓存未更新（最常见）")
                print("   2. Integration 连接的数据库和配置的不一致")
                print("   3. 需要更多时间等待")
                print()
                return False

        except Exception as e:
            print(f"❌ 无法访问数据库: {e}")
            print()
            print("这可能意味着:")
            print("   1. Integration 没有连接到这个数据库")
            print("   2. Database ID 不正确")
            print("   3. API Key 权限不足")
            print()
            return False

    except Exception as e:
        print(f"❌ 验证失败: {e}")
        import traceback
        traceback.print_exc()
        return False


def wait_and_retry():
    """等待并重试"""
    print("=" * 80)
    print("⏰ Notion API 缓存等待程序")
    print("=" * 80)
    print()
    print("Notion API 有时需要 5-10 分钟来更新 Integration 权限")
    print()

    # 首次检查
    print("🔍 第 1 次检查...")
    success = verify_integration()

    if success:
        print()
        print("=" * 80)
        print("✅ 配置正确！")
        print("=" * 80)
        return True

    # 如果失败，询问是否等待
    print()
    print("⏱️  建议等待 5-10 分钟让 Notion API 更新")
    print()
    print("你可以:")
    print("   1. 等待 5-10 分钟后重新运行: python3 diagnose_notion.py")
    print("   2. 或者按 Ctrl+C 取消，稍后手动重试")
    print()

    try:
        for i in range(1, 6):
            print(f"⏳ 等待中... {i * 2} 分钟")
            time.sleep(120)  # 等待 2 分钟

            print()
            print(f"🔍 第 {i + 1} 次检查...")
            success = verify_integration()

            if success:
                print()
                print("=" * 80)
                print("✅ 配置正确！API 已更新！")
                print("=" * 80)
                return True

            print()
            if i < 5:
                print(f"⏳ 继续等待 2 分钟... (还可以重试 {5 - i} 次)")

        print()
        print("❌ 已等待 10 分钟，API 仍未更新")
        print()
        print("🔧 建议检查:")
        print("   1. 确认 Integration 名称是 'Content Analysis System'")
        print("   2. 确认数据库 ID 正确")
        print("   3. 尝试重新创建 Integration")
        print()

    except KeyboardInterrupt:
        print()
        print("⏸️  已取消等待")
        print("请稍后手动运行: python3 diagnose_notion.py")
        print()

    return False


if __name__ == '__main__':
    wait_and_retry()
