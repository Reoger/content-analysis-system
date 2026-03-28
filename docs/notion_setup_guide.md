# Notion 数据库设置指南

## 📋 需要创建的属性

在你的 Notion 数据库中，需要添加以下属性（点击表头的 "+" 添加新列）：

| 属性名称 | 类型 | 说明 |
|---------|------|------|
| **Title** | Title | 标题（默认已有） |
| **Platform** | Select | 平台选择，选项：Zhihu, Weibo, Xiaohongshu, Douyin, Wechat, Toutiao |
| **URL** | URL | 文章链接 |
| **Title Analysis** | Text | 标题分析内容 |
| **Content Structure** | Text | 内容结构分析 |
| **Emotional Value** | Multi-select | 情感价值标签 |
| **Tags** | Multi-select | 文章标签 |
| **Success Score** | Number | 成功分数 (0-10) |
| **Target Audience** | Text | 目标受众描述 |
| **Collected At** | Date | 收集日期 |

## 🔧 设置步骤

1. **打开你的数据库**：
   ```
   https://www.notion.so/331375c9d3b58046b664e9090b558ad0
   ```

2. **添加属性**：
   - 点击表格右上角的 **"Properties"** 或表头的 **"+"**
   - 逐一添加上述属性
   - 注意类型必须完全匹配

3. **Platform 选择项**：
   - 创建 "Platform" 属性后
   - 点击进入属性设置
   - 添加选项：Zhihu, Weibo, Xiaohongshu, Douyin, Wechat, Toutiao

4. **完成设置**：
   - 所有属性添加完成后
   - 数据库应该有 11 列（包括默认的 Title 列）

## ✅ 验证设置

完成后运行测试：
```bash
python3 test_full_system.py
```

如果所有属性都正确，你应该看到 "✅ 成功存储 1 条分析到 Notion"

## 🎯 快速设置提示

- 属性名称必须**完全匹配**（包括大小写）
- 类型必须正确（Text vs Multi-select）
- Success Score 必须是 Number 类型
- Platform 必须先添加选项才能使用

设置完成后，系统就能自动将分析结果保存到 Notion 了！
