# 快速开始指南

## 5 分钟快速上手

### 步骤 1: 安装依赖

```bash
pip install -r requirements.txt
```

### 步骤 2: 配置 API Keys

编辑 `.env` 文件：

```bash
AI_PROVIDER=zhipuai
ZHIPUAI_API_KEY=your_key_here
NOTION_API_KEY=your_key_here
NOTION_DATABASE_ID=your_id_here
```

**获取 API Keys**：
- ZhipuAI: https://bigmodel.cn/usercenter/proj-mgmt/apikeys
- Notion: https://www.notion.so/my-integrations

### 步骤 3: 设置 Notion 数据库

1. 在 Notion 中创建 Table 数据库
2. 添加 Integration 连接
3. 添加 10 个必需属性（详见 [NOTION_SETUP.md](NOTION_SETUP.md)）

快速验证：
```bash
python3 tools/diagnose_notion.py
```

### 步骤 4: 运行系统

```bash
# 完整流程
python3 main.py --full-pipeline
```

## 常用命令

### 测试各模块

```bash
# 测试 ZhipuAI
python3 tests/test_zhipuai_api.py

# 测试 Notion 连接
python3 tools/diagnose_notion.py

# 完整系统测试
python3 tests/test_full_system.py
```

### 单独运行各阶段

```bash
# 只爬取
python3 main.py --crawl-only

# 只分析
python3 main.py --analyze-only

# 只生成
python3 main.py --generate-only
```

### 指定平台

```bash
# 只爬取微博
python3 main.py --crawl-only --platforms weibo

# 爬取多个平台
python3 main.py --crawl-only --platforms weibo,zhihu --limit 5
```

## 输出位置

### Notion 数据库
所有分析结果都会存储在你的 Notion 数据库中，包括：
- 原始文章信息
- AI 分析结果
- 成功评分
- 标签和分类

### 生成的文件
内容导出到 `data/generated/`：
- `TIMESTAMP_title.md` - Markdown 格式
- `TIMESTAMP_title.json` - JSON 格式

### 日志文件
日志保存在 `logs/`：
- `app.log` - 所有日志
- `errors.log` - 错误日志

## 故障排除

### 问题 1: Notion API 看不到属性

**解决方案**：
```bash
# 运行诊断工具
python3 tools/diagnose_notion.py

# 确认：
# 1. 数据库类型是 Table
# 2. Integration 已连接
# 3. 属性名称完全匹配
```

### 问题 2: ZhipuAI API 调用失败

**解决方案**：
```bash
# 测试 API 连接
python3 tests/test_zhipuai_api.py

# 检查：
# 1. API Key 是否正确
# 2. 账户是否有配额
# 3. 网络连接是否正常
```

### 问题 3: 爬虫无法工作

**解决方案**：
- 微博：应该可以正常工作
- 知乎：需要认证（401 错误）
- 其他平台：功能有限

查看日志了解详情：
```bash
tail -f logs/app.log
```

## 下一步

1. **查看分析结果**：在 Notion 中查看存储的文章分析
2. **生成内容**：运行 `python3 main.py --generate-only`
3. **定制配置**：编辑 `config/config.yaml`
4. **阅读文档**：
   - [PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md) - 系统架构
   - [API_REFERENCE.md](API_REFERENCE.md) - API 文档
   - [NOTION_SETUP.md](NOTION_SETUP.md) - Notion 设置详解

## 提示

- **首次运行**建议先测试单个平台
- **定期检查** Notion 数据库确保数据正确存储
- **查看日志**了解系统运行状态
- **调整配置**优化分析和生成效果

## 需要帮助？

1. 查看文档
2. 运行诊断工具
3. 检查日志文件
4. 提交 Issue

祝你使用愉快！🚀
