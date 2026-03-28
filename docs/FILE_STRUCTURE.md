# 项目文件说明

## 根目录文件

| 文件 | 说明 |
|------|------|
| `README.md` | 项目主文档 |
| `LICENSE` | MIT 许可证 |
| `requirements.txt` | Python 依赖 |
| `.env.example` | 环境变量模板 |
| `.gitignore` | Git 忽略规则 |
| `main.py` | 主入口程序 |

## 目录结构

### 📁 config/ - 配置文件
- `config.yaml` - 系统主配置
- `prompts.yaml` - AI 提示词模板

### 📁 src/ - 源代码

#### 📁 analyzers/ - AI 分析模块
- `ai_factory.py` - AI 客户端工厂（支持多提供商）
- `claude_client.py` - Claude API 客户端
- `zhipuai_client.py` - ZhipuAI 客户端
- `content_analyzer.py` - 内容分析器

#### 📁 crawlers/ - 爬虫模块
- `base.py` - 基础爬虫类
- `zhihu.py` - 知乎爬虫
- `weibo.py` - 微博爬虫
- `xiaohongshu.py` - 小红书爬虫
- `douyin.py` - 抖音爬虫
- `wechat.py` - 微信爬虫
- `toutiao.py` - 今日头条爬虫

#### 📁 knowledge/ - 知识库模块
- `notion_client.py` - Notion API 客户端

#### 📁 creators/ - 内容生成模块
- `content_creator.py` - 内容生成器

#### 📁 publishers/ - 发布模块
- `publisher.py` - 发布器基类
- `review.py` - 内容审核
- `file_publisher.py` - 文件导出

#### 📁 utils/ - 工具模块
- `config.py` - 配置加载器
- `logger.py` - 日志工具

#### 📁 scheduler/ - 调度模块（待实现）

### 📁 tools/ - 诊断和工具脚本

#### Notion 相关
- `diagnose_notion.py` - Notion 配置诊断
- `check_database_type.py` - 检查数据库类型
- `check_page_properties.py` - 检查页面属性
- `notion_permission_fix.py` - 权限修复工具
- `notion_detailed_setup.py` - 详细设置指南

#### 测试工具
- `demo_system.py` - 系统演示
- `create_test_page.py` - 创建测试页面
- `test_insert_data.py` - 测试数据插入
- `verify_integration.py` - 验证 Integration
- `verify_install.py` - 验证安装

### 📁 tests/ - 测试文件
- `test_zhipuai_api.py` - ZhipuAI API 测试
- `test_notion_connection.py` - Notion 连接测试
- `test_full_system.py` - 完整系统测试
- `test_pipeline.py` - 流程测试
- 其他测试文件...

### 📁 docs/ - 文档
- `QUICK_START.md` - 快速开始指南
- `PROJECT_OVERVIEW.md` - 项目概览
- `API_REFERENCE.md` - API 参考文档
- `NOTION_SETUP.md` - Notion 设置指南
- `CONTRIBUTING.md` - 贡献指南
- `CHANGELOG.md` - 变更日志
- `ZHIPUAI_SETUP.md` - ZhipuAI 设置指南

### 📁 data/ - 数据目录
- `crawled/` - 爬取的原始数据
- `generated/` - 生成的内容
- `test/` - 测试数据

### 📁 logs/ - 日志文件
- `app.log` - 应用日志
- `errors.log` - 错误日志

### 📁 scripts/ - 脚本文件
- 各种辅助脚本

## 使用建议

### 新用户
1. 阅读 `README.md` 了解项目
2. 按照 `docs/QUICK_START.md` 快速开始
3. 查看 `docs/NOTION_SETUP.md` 设置 Notion

### 开发者
1. 阅读 `docs/PROJECT_OVERVIEW.md` 了解架构
2. 参考 `docs/API_REFERENCE.md` 了解 API
3. 查看 `docs/CONTRIBUTING.md` 了解如何贡献

### 故障排除
1. 运行 `tools/diagnose_notion.py` 检查 Notion
2. 查看 `logs/app.log` 了解详细信息
3. 运行 `tests/test_zhipuai_api.py` 测试 API

## 文件用途

### 配置文件
- **.env**: 存储敏感信息（API Keys）
- **config.yaml**: 系统行为配置
- **prompts.yaml**: AI 提示词模板

### 数据文件
- **data/crawled/**: 原始爬取数据
- **data/generated/**: AI 生成的内容
- **Notion 数据库**: 结构化的知识库

### 日志文件
- **logs/app.log**: 所有系统日志
- **logs/errors.log**: 仅错误日志

## 维护建议

### 定期清理
```bash
# 清理旧日志（保留最近 7 天）
find logs/ -name "*.log" -mtime +7 -delete

# 清理生成的数据（可选）
# data/generated/ 文件会持续增长
```

### 备份建议
- 定期备份 Notion 数据库
- 备份重要的生成内容
- 备份配置文件

### 监控建议
- 定期检查日志文件大小
- 监控 API 配额使用
- 检查生成内容质量
