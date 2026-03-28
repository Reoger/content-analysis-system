# API 参考文档

## 主入口 (main.py)

### 命令行接口

```bash
python3 main.py [OPTIONS]
```

**选项**：
- `--full-pipeline` - 运行完整流程
- `--crawl-only` - 只爬取内容
- `--analyze-only` - 只分析内容
- `--generate-only` - 只生成内容
- `--platforms <platforms>` - 指定平台（逗号分隔）
- `--limit <number>` - 限制爬取数量

**示例**：
```bash
# 完整流程
python3 main.py --full-pipeline

# 只爬取微博和知乎
python3 main.py --crawl-only --platforms weibo,zhihu --limit 5

# 只生成内容
python3 main.py --generate-only
```

## 核心模块

### 1. ContentAnalyzer

内容分析器，使用 AI 分析文章的成功因素。

**方法**：
- `analyze_articles(articles, max_workers=3)` - 批量分析文章
- `_analyze_single_article(article)` - 分析单篇文章

**参数**：
- `articles` - 文章列表
- `max_workers` - 并发数（默认 3）

**返回**：
```python
[
    {
        'article': {...},  # 原始文章
        'analysis': {...}  # 分析结果
    }
]
```

### 2. NotionClient

Notion API 客户端，管理知识库。

**方法**：
- `insert_article_analysis(article, analysis)` - 插入单条分析
- `insert_batch_analyses(data_list, delay=0.5)` - 批量插入
- `query_articles(filters, limit)` - 查询文章
- `get_top_articles(limit, min_score)` - 获取高分文章

**参数**：
- `article` - 文章数据
- `analysis` - 分析结果
- `delay` - 插入延迟（秒）
- `filters` - 过滤条件
- `limit` - 返回数量
- `min_score` - 最低分数

### 3. ContentCreator

内容生成器，基于成功模式生成新内容。

**方法**：
- `generate_from_local_analysis(reference_count=3, generate_count=2)` - 从本地分析生成
- `generate_from_notion_top(reference_count=3, generate_count=2)` - 从 Notion 高分文章生成

**参数**：
- `reference_count` - 参考文章数量
- `generate_count` - 生成文章数量

**返回**：
```python
[
    {
        'title': '生成的标题',
        'content': '生成的内容',
        'tags': ['标签1', '标签2'],
        'rationale': '生成理由'
    }
]
```

### 4. FilePublisher

文件发布器，导出内容到文件。

**方法**：
- `publish(content)` - 发布内容

**导出格式**：
- Markdown: `data/generated/TIMESTAMP_title.md`
- JSON: `data/generated/TIMESTAMP_title.json`

## 爬虫接口

### BaseCrawler

所有爬虫的基类。

**方法**：
- `fetch_hot_list(limit=10)` - 爬取热点列表（抽象方法）
- `_standardize_output(...)` - 标准化输出格式

**标准化输出格式**：
```python
{
    'platform': '平台名称',
    'title': '文章标题',
    'content': '文章内容',
    'url': '文章链接',
    'metrics': {
        'views': 1000,
        'likes': 100,
        # ... 其他指标
    },
    'tags': ['标签1', '标签2'],
    'collected_at': '2026-03-28T12:00:00',
    'extra_data': {}
}
```

### 平台爬虫

#### ZhihuCrawler
知乎爬虫，使用知乎公开 API。

**API 端点**：
- `https://www.zhihu.com/api/v3/feed/topstory/hot-lists/total`

#### WeiboCrawler
微博爬虫，使用微博公开 API。

**API 端点**：
- `https://weibo.com/ajax/side/hotSearch`

## AI 客户端

### ZhipuAIClient

ZhipuAI API 客户端。

**方法**：
- `analyze_content(content, title, platform, url)` - 分析内容
- `generate_content(reference_articles)` - 生成内容
- `chat(prompt)` - 通用对话

**参数**：
- `content` - 文章内容
- `title` - 文章标题
- `platform` - 平台名称
- `url` - 文章链接
- `reference_articles` - 参考文章列表

**返回**：
- `analyze_content`: 分析结果字典
- `generate_content`: 生成的内容字典

### ClaudeClient

Claude API 客户端（备用）。

接口与 ZhipuAIClient 相同。

## 工具函数

### Config

配置加载器。

**方法**：
- `get(key, default=None)` - 获取配置值
- `get_all()` - 获取所有配置

**使用**：
```python
from src.utils.config import Config

config = Config()
api_key = config.get('zhipuai.api_key')
```

### Logger

日志工具（使用 loguru）。

**日志级别**：
- DEBUG - 详细调试信息
- INFO - 一般信息
- WARNING - 警告信息
- ERROR - 错误信息

**日志文件**：
- `logs/app.log` - 所有日志
- `logs/errors.log` - 仅错误日志

## 错误处理

### 重试机制

所有网络请求都有自动重试机制：

```python
@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=10))
def some_network_request():
    # 网络请求代码
    pass
```

### 异常处理

主要异常类型：
- `NetworkError` - 网络连接错误
- `APIError` - API 调用错误
- `ConfigError` - 配置错误
- `DataError` - 数据格式错误

## 数据模型

### Article（文章）
```python
{
    'platform': str,      # 平台名称
    'title': str,         # 标题
    'content': str,       # 内容
    'url': str,          # 链接
    'metrics': dict,     # 热度指标
    'tags': list,        # 标签
    'collected_at': str  # 收集时间
}
```

### Analysis（分析）
```python
{
    'title_analysis': str,          # 标题分析
    'content_structure': str,       # 内容结构
    'emotional_value': list,        # 情感价值
    'spread_factors': list,         # 传播因素
    'target_audience': str,         # 目标受众
    'key_tags': list,              # 关键标签
    'success_score': int           # 成功分数
}
```

### GeneratedContent（生成内容）
```python
{
    'title': str,         # 标题
    'content': str,       # 内容
    'tags': list,        # 标签
    'rationale': str     # 生成理由
}
```
