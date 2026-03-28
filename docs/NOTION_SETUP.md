# Notion 数据库设置指南

## 快速设置

### 1. 创建数据库

1. 在 Notion 中创建一个新页面
2. 输入 `/table` 并选择 **"Table - Database"**
3. 命名数据库，例如：`Content Analysis Database`

### 2. 添加 Integration 连接

1. 打开数据库页面
2. 点击右上角 **"..."** → **"Add connections"**
3. 选择或创建你的 Integration
4. 获取 API Key：访问 https://www.notion.so/my-integrations

### 3. 添加必需属性

点击表格右上角的 **"Properties"** → **"New property"**，按以下顺序添加 10 个属性：

| # | 属性名 | 类型 | 说明 |
|---|--------|------|------|
| 1 | `Title` | Title | 文章标题（将默认的 Name 改为 Title） |
| 2 | `Platform` | Select | 平台选择 |
| 3 | `URL` | URL | 文章链接 |
| 4 | `Title Analysis` | Text | 标题分析 |
| 5 | `Content Structure` | Text | 内容结构 |
| 6 | `Emotional Value` | Multi-select | 情感标签 |
| 7 | `Tags` | Multi-select | 文章标签 |
| 8 | `Success Score` | Number | 成功分数 (0-10) |
| 9 | `Target Audience` | Text | 目标受众 |
| 10 | `Collected At` | Date | 收集日期 |

### 4. 配置 Platform 属性

对于 `Platform` 属性，需要添加以下选项：
- Zhihu (知乎)
- Weibo (微博)
- Xiaohongshu (小红书)
- Douyin (抖音)
- Wechat (微信)
- Toutiao (今日头条)

### 5. 获取数据库 ID

1. 打开数据库页面
2. 从浏览器地址栏复制 URL
3. URL 格式：`https://www.notion.so/xxxxxx`
4. 数据库 ID 就是 URL 中的字符串

### 6. 更新配置

将获取的以下信息更新到 `.env` 文件：

```bash
NOTION_API_KEY=your_notion_api_key_here
NOTION_DATABASE_ID=your_notion_database_id_here
```

## 验证设置

运行诊断工具验证配置：

```bash
python3 tools/diagnose_notion.py
```

应该看到：✅ Notion 数据库配置正确!

## 常见问题

### Q: API 看不到属性？

**A**: 确保：
1. 数据库类型是 Table（不是其他视图）
2. Integration 已添加到数据库
3. 等待 2-3 分钟让 Notion API 更新

### Q: 属性名称不匹配？

**A**: 属性名称必须**完全一致**，包括大小写和空格。

### Q: 如何获取 Integration API Key？

**A**:
1. 访问 https://www.notion.so/my-integrations
2. 创建新的 Integration 或选择已有的
3. 复制 "Internal Integration Token"
