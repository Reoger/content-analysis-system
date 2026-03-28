# 项目概览

## 系统架构

本系统采用模块化设计，分为 6 个核心模块：

### 1. 爬虫模块 (Crawlers)
负责从各大平台爬取热点内容。

**文件结构**：
```
src/crawlers/
├── base.py          # 基础爬虫类（抽象基类）
├── zhihu.py         # 知乎爬虫
├── weibo.py         # 微博爬虫
├── xiaohongshu.py   # 小红书爬虫
├── douyin.py        # 抖音爬虫
├── wechat.py        # 微信爬虫
└── toutiao.py       # 今日头条爬虫
```

**输出格式**：
```python
{
    'platform': '平台名称',
    'title': '文章标题',
    'content': '文章内容',
    'url': '文章链接',
    'metrics': {'热度指标'},
    'tags': ['标签列表'],
    'collected_at': '收集时间'
}
```

### 2. 分析模块 (Analyzers)
使用 AI 分析内容的成功因素。

**文件结构**：
```
src/analyzers/
├── ai_factory.py         # AI 客户端工厂（支持多 AI 提供商）
├── claude_client.py      # Claude API 客户端
├── zhipuai_client.py     # ZhipuAI 客户端
└── content_analyzer.py   # 内容分析器
```

**分析输出**：
```python
{
    'title_analysis': '标题分析',
    'content_structure': '内容结构',
    'emotional_value': ['情感标签'],
    'spread_factors': ['传播因素'],
    'target_audience': '目标受众',
    'key_tags': ['关键标签'],
    'success_score': 8  # 1-10 分
}
```

### 3. 知识库模块 (Knowledge)
管理和存储分析结果。

**文件结构**：
```
src/knowledge/
└── notion_client.py      # Notion API 客户端
```

**主要功能**：
- 插入分析结果到 Notion
- 查询历史分析
- 获取高分文章

### 4. 生成模块 (Creators)
基于成功模式生成新内容。

**文件结构**：
```
src/creators/
└── content_creator.py    # 内容生成器
```

**生成策略**：
- 保留：标题格式、内容结构、情感触发
- 改变：具体案例、数据、故事

### 5. 发布模块 (Publishers)
处理内容审核和导出。

**文件结构**：
```
src/publishers/
├── publisher.py          # 发布器基类
├── review.py             # 内容审核
└── file_publisher.py     # 文件导出
```

**导出格式**：
- Markdown (`.md`)
- JSON (`.json`)

### 6. 工具模块 (Utils)
提供配置管理和日志功能。

**文件结构**：
```
src/utils/
├── config.py             # 配置加载
└── logger.py             # 日志工具
```

## 数据流程

```
┌─────────────┐
│   Crawlers  │ 爬取热点内容
└──────┬──────┘
       ↓
┌─────────────┐
│  Analyzers  │ AI 分析成功因素
└──────┬──────┘
       ↓
┌─────────────┐
│  Knowledge  │ 存储到 Notion
└──────┬──────┘
       ↓
┌─────────────┐
│  Creators   │ 生成衍生内容
└──────┬──────┘
       ↓
┌─────────────┐
│  Publishers │ 审核和导出
└─────────────┘
```

## 配置文件

### config.yaml
系统主配置文件，包含：
- AI 提供商选择
- 模型参数
- Notion 连接信息
- 爬虫设置
- 生成参数

### prompts.yaml
AI 提示词模板，包含：
- 内容分析提示词
- 内容生成提示词

## 日志系统

使用 loguru 实现结构化日志：

```
logs/
├── app.log         # 所有日志（按天轮转）
└── errors.log      # 错误日志（保留 30 天）
```

## 扩展开发

### 添加新平台爬虫

1. 继承 `BaseCrawler`
2. 实现 `fetch_hot_list()` 方法
3. 返回标准化的数据格式

示例：
```python
from src.crawlers.base import BaseCrawler

class NewPlatformCrawler(BaseCrawler):
    def __init__(self):
        super().__init__()
        self.platform_name = "NewPlatform"

    def fetch_hot_list(self, limit=10):
        # 实现爬取逻辑
        return [standardized_data]
```

### 添加新的 AI 提供商

1. 在 `src/analyzers/` 创建新的客户端文件
2. 实现相同的接口
3. 在 `ai_factory.py` 中注册

## 性能优化

- 使用并发分析（ThreadPoolExecutor）
- 批量插入 Notion（带延迟避免速率限制）
- 增量爬取（避免重复内容）

## 安全考虑

- API Keys 存储在 `.env` 文件（不提交到 git）
- 请求重试机制（处理网络波动）
- 日志脱敏（不记录敏感信息）
