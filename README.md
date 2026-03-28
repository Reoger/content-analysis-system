# 多平台内容分析与自动化系统

一个基于 AI 的内容分析、学习和自动化生成系统，支持从多个中文内容平台爬取热点内容，使用深度学习分析成功因素，并基于分析结果生成高质量衍生内容。

## 🎯 项目功能

### 核心功能
1. **多平台内容爬取**：从微博、知乎、小红书、抖音、微信公众号、今日头条等平台爬取热点内容
2. **AI 智能分析**：使用 ZhipuAI (智谱AI) 分析内容的成功因素（标题结构、情感价值、传播因素等）
3. **知识库管理**：将分析结果结构化存储到 Notion 数据库，方便查询和学习
4. **内容生成**：基于成功模式自动生成高质量的衍生内容
5. **多格式导出**：支持导出为 Markdown、JSON 等多种格式

### 分析维度
- **标题分析**：结构、关键词、情感倾向
- **内容结构**：段落组织、论证逻辑
- **情感价值**：触发的情感类型（共鸣、好奇、实用等）
- **传播因素**：社交货币、分享性、话题性
- **目标受众**：人群特征、需求分析
- **成功评分**：1-10 分的传播潜力预测

## 🚀 快速开始

### 环境要求
- Python 3.9+
- ZhipuAI API Key ([获取地址](https://bigmodel.cn/usercenter/proj-mgmt/apikeys))
- Notion API Key 和 Database ID

### 安装依赖

```bash
pip install -r requirements.txt
```

### 配置环境变量

编辑 `.env` 文件：

```bash
AI_PROVIDER=zhipuai
ZHIPUAI_API_KEY=your_zhipuai_api_key_here
NOTION_API_KEY=your_notion_api_key_here
NOTION_DATABASE_ID=your_notion_database_id_here
```

### Notion 数据库设置

1. 在 Notion 中创建一个新的 Table 数据库
2. 添加 Integration 连接
3. 添加必需的属性（详见 [docs/NOTION_SETUP.md](docs/NOTION_SETUP.md)）

### 运行系统

```bash
# 运行完整流程
python3 main.py --full-pipeline

# 只爬取内容
python3 main.py --crawl-only

# 只分析内容
python3 main.py --analyze-only

# 只生成内容
python3 main.py --generate-only
```

## 📁 项目结构

```
.
├── main.py                    # 主入口文件
├── config/                    # 配置文件
│   ├── config.yaml           # 系统配置
│   └── prompts.yaml          # AI 提示词模板
├── src/                      # 源代码
│   ├── analyzers/           # AI 分析模块
│   ├── crawlers/            # 爬虫模块
│   ├── knowledge/           # 知识库模块
│   ├── creators/            # 内容生成模块
│   ├── publishers/          # 发布模块
│   └── utils/               # 工具模块
├── tools/                   # 诊断和工具脚本
├── tests/                   # 测试文件
├── docs/                    # 文档
├── data/                    # 数据目录
│   ├── crawled/            # 爬取的原始数据
│   └── generated/          # 生成的内容
└── logs/                    # 日志文件
```

## 🛠️ 技术栈

- **Python 3.9+**
- **AI 模型**：ZhipuAI (glm-4-flash)
- **数据存储**：Notion API
- **爬虫**：requests, beautifulsoup4
- **日志**：loguru
- **配置管理**：pyyaml, python-dotenv

## 📊 支持的平台

| 平台 | 状态 | 说明 |
|------|------|------|
| 微博 | ✅ 可用 | 公开 API |
| 知乎 | ⚠️ 需认证 | 需要登录认证 |
| 小红书 | ⚠️ 有限 | 需要 API 逆向工程 |
| 抖音 | ⚠️ 有限 | 需要 API 逆向工程 |
| 微信 | ⚠️ 有限 | 需要 HTML 解析 |
| 今日头条 | ⚠️ 有限 | 需要 HTML 解析 |

## 📈 数据流程

```
1. 爬取 (Crawlers)
   ↓
2. 分析 (AI Analyzers)
   ↓
3. 存储 (Notion Knowledge Base)
   ↓
4. 生成 (Content Creators)
   ↓
5. 审核 (Review)
   ↓
6. 发布/导出 (Publishers)
```

## 🔧 故障排除

### Notion 连接问题

```bash
# 运行诊断工具
python3 tools/diagnose_notion.py
```

### ZhipuAI API 问题

```bash
# 测试 API 连接
python3 tests/test_zhipuai_api.py
```

### 常见问题

1. **Notion API 看不到属性**
   - 确保数据库类型是 Table
   - 确保 Integration 已添加连接
   - 等待 2-3 分钟让 API 更新

2. **爬虫无法工作**
   - 某些平台需要登录认证
   - 检查网络连接
   - 查看日志文件了解详情

## 📝 开发计划

- [ ] 完善所有平台的爬虫
- [ ] 添加更多 AI 模型支持
- [ ] 实现定时任务自动运行
- [ ] 添加数据可视化功能
- [ ] 支持更多发布平台
- [ ] Web 界面

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

MIT License

## 🙏 致谢

- ZhipuAI (智谱AI) - 提供强大的中文 AI 分析能力
- Notion - 提供优雅的知识管理平台
- 所有开源贡献者

---

**注意**：本系统仅供学习和研究使用，请遵守各平台的服务条款和 robots.txt 规定。
