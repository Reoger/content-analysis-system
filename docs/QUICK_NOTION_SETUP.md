# 🔧 Notion 数据库快速设置

## 问题诊断结果
❌ 数据库完全没有属性 - 需要添加 10 个属性列

## ⚡ 5 分钟快速设置

### 1. 打开数据库
```
https://www.notion.so/331375c9d3b58046b664e9090b558ad0
```

### 2. 添加属性列

点击表格右上角 **"Properties"** → **"New property"**

按以下顺序添加 10 个属性：

| # | 属性名 | 类型 | 说明 |
|---|--------|------|------|
| 1 | `Title` | Title | 默认已有 |
| 2 | `Platform` | Select | 添加选项: Zhihu, Weibo, Xiaohongshu, Douyin, Wechat, Toutiao |
| 3 | `URL` | URL | 文章链接 |
| 4 | `Title Analysis` | Text | 标题分析 |
| 5 | `Content Structure` | Text | 内容结构 |
| 6 | `Emotional Value` | Multi-select | 情感标签 |
| 7 | `Tags` | Multi-select | 文章标签 |
| 8 | `Success Score` | Number | 成功分数 |
| 9 | `Target Audience` | Text | 目标受众 |
| 10 | `Collected At` | Date | 收集日期 |

### 3. 验证设置

```bash
python3 diagnose_notion.py
```

应该看到：✅ Notion 数据库配置正确!

## 🎯 图文步骤

1. **打开数据库**
   - 访问你的 Notion 数据库链接

2. **添加新属性**
   - 点击右上角 "Properties"
   - 点击 "New property"

3. **填写属性信息**
   - Property name: 输入属性名（必须完全匹配）
   - Property type: 选择类型

4. **重复 10 次**
   - 为每个属性重复步骤 2-3

## ⚠️ 关键注意事项

- ✅ 属性名必须**完全一致**（包括大小写）
- ✅ 类型必须**完全正确**
- ✅ Platform 属性需要**先添加选项**

## 📱 设置完成后

1. 运行验证：`python3 diagnose_notion.py`
2. 测试系统：`python3 demo_system.py`
3. 完整流程：`python3 main.py --full-pipeline`

## 🆘 遇到问题？

如果设置后仍有问题，检查：
1. 属性名是否有额外空格
2. 类型选择是否正确
3. Platform 属性是否添加了选项

设置完成后 Notion 就能正常存储分析结果了！
