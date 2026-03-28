#!/usr/bin/env python3
"""
Notion 数据库详细设置指南
"""

print("=" * 80)
print("📚 NOTION 数据库设置详细指南")
print("=" * 80)
print()

print("📍 第一步：打开数据库")
print("   访问: https://www.notion.so/331375c9d3b58046b664e9090b558ad0")
print()

print("📍 第二步：添加属性")
print("   点击表格右上角的 'Properties' 或表头的 '+'")
print()

print("📝 需要添加的 10 个属性（按顺序）:")
print()

properties = [
    {
        'name': 'Title',
        'type': 'title',
        'description': '文章标题（数据库默认已有）',
        'setup': '通常默认存在，如果没有则选择 "Title" 类型'
    },
    {
        'name': 'Platform',
        'type': 'select',
        'description': '平台选择',
        'setup': '选择 "Select" 类型 → 点击 "Add option" → 添加: Zhihu, Weibo, Xiaohongshu, Douyin, Wechat, Toutiao'
    },
    {
        'name': 'URL',
        'type': 'url',
        'description': '文章链接',
        'setup': '选择 "URL" 类型'
    },
    {
        'name': 'Title Analysis',
        'type': 'text',
        'description': '标题分析内容',
        'setup': '选择 "Text" 类型'
    },
    {
        'name': 'Content Structure',
        'type': 'text',
        'description': '内容结构分析',
        'setup': '选择 "Text" 类型'
    },
    {
        'name': 'Emotional Value',
        'type': 'multi_select',
        'description': '情感价值标签',
        'setup': '选择 "Multi-select" 类型 → 预设一些选项: 希望, 鼓励, 共鸣, 好奇, 实用'
    },
    {
        'name': 'Tags',
        'type': 'multi_select',
        'description': '文章标签',
        'setup': '选择 "Multi-select" 类型 → 预设一些常用标签'
    },
    {
        'name': 'Success Score',
        'type': 'number',
        'description': '成功分数 (0-10)',
        'setup': '选择 "Number" 类型 → Format: 数字'
    },
    {
        'name': 'Target Audience',
        'type': 'text',
        'description': '目标受众描述',
        'setup': '选择 "Text" 类型'
    },
    {
        'name': 'Collected At',
        'type': 'date',
        'description': '收集日期',
        'setup': '选择 "Date" 类型 → Include time: 可选'
    }
]

for i, prop in enumerate(properties, 1):
    print(f"{i}. {prop['name']} ({prop['type']})")
    print(f"   描述: {prop['description']}")
    print(f"   设置: {prop['setup']}")
    print()

print("=" * 80)
print("⚠️  重要提示:")
print("=" * 80)
print()
print("1. 属性名称必须完全匹配（包括大小写和空格）")
print("2. 类型必须完全正确")
print("3. 'Title' 属性通常默认存在")
print("4. Platform 属性需要先添加选项才能使用")
print()

print("=" * 80)
print("✅ 完成后验证")
print("=" * 80)
print()
print("运行诊断工具检查:")
print("   python3 diagnose_notion.py")
print()
print("如果看到 '✅ Notion 数据库配置正确!' 就说明设置成功了")
print()

print("=" * 80)
print("🎯 快速参考")
print("=" * 80)
print()
print("属性类型对照:")
print("• title    = 标题类型（第一列，默认存在）")
print("• select   = 单选（下拉选择）")
print("• url      = 网址类型")
print("• text     = 长文本类型")
print("• multi_select = 多选标签")
print("• number   = 数字类型")
print("• date     = 日期类型")
print()

print("=" * 80)
