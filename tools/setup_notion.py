#!/usr/bin/env python3
"""
Notion Database Setup Guide
"""

print("=" * 80)
print("NOTION 数据库配置指南")
print("=" * 80)
print()

print("✅ 你的数据库 ID 已配置:")
print("   NOTION_DATABASE_ID=331375c9d3b58046b664e9090b558ad0")
print()

print("📋 接下来的步骤:")
print()

print("1️⃣  获取 Notion API Key")
print("   - 访问: https://www.notion.so/my-integrations")
print("   - 点击 '+ New integration'")
print("   - 填写名称: Content Analysis System")
print("   - 选择你的工作区")
print("   - 点击 'Submit' 创建")
print("   - 复制 'Internal Integration Token'")
print()

print("2️⃣  给数据库添加权限")
print("   - 打开你的数据库页面")
print("   - 点击右上角 '...'")
print("   - 选择 'Add connections'")
print("   - 找到并选择 'Content Analysis System'")
print()

print("3️⃣  配置 .env 文件")
print("   - 编辑 .env 文件")
print("   - 添加你的 NOTION_API_KEY")
print("   例如: NOTION_API_KEY=secret_xxxxxxxxxxxxx")
print()

print("4️⃣  确保数据库有以下列:")
print("   ✅ Title (标题)")
print("   ✅ Platform (选择类型)")
print("   ✅ URL (网址)")
print("   ✅ Title Analysis (文本)")
print("   ✅ Content Structure (文本)")
print("   ✅ Emotional Value (多选)")
print("   ✅ Tags (多选)")
print("   ✅ Success Score (数字)")
print("   ✅ Target Audience (文本)")
print("   ✅ Collected At (日期)")
print()

print("🧪 测试连接:")
print("   python3 test_notion.py")
print()

print("📚 完成后可以运行:")
print("   python3 main.py --full-pipeline")
print()

print("=" * 80)
