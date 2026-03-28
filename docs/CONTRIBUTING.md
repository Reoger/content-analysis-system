# 贡献指南

感谢你对本项目的关注！我们欢迎各种形式的贡献。

## 如何贡献

### 报告 Bug

请在 Issues 中提交 Bug 报告，包括：

1. **清晰的标题**：描述问题
2. **环境信息**：
   - Python 版本
   - 操作系统
   - 依赖版本
3. **复现步骤**：详细的重现步骤
4. **预期行为**：你期望发生什么
5. **实际行为**：实际发生了什么
6. **日志**：相关的错误日志

### 提出功能建议

1. 检查是否已有类似的建议
2. 清晰描述新功能
3. 说明为什么这个功能有用
4. 提供使用示例

### 提交代码

#### 开发流程

1. **Fork 项目**
   ```bash
   # 在 GitHub 上 Fork 项目
   git clone https://github.com/your-username/video.git
   cd video
   ```

2. **创建分支**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **进行开发**
   - 遵循代码风格
   - 添加必要的测试
   - 更新文档

4. **测试**
   ```bash
   # 运行测试
   python3 tests/test_full_system.py

   # 测试特定模块
   python3 tests/test_zhipuai_api.py
   ```

5. **提交更改**
   ```bash
   git add .
   git commit -m "描述你的更改"
   ```

6. **推送到 Fork**
   ```bash
   git push origin feature/your-feature-name
   ```

7. **创建 Pull Request**
   - 在 GitHub 上创建 PR
   - 描述你的更改
   - 引用相关的 Issue

#### 代码风格

- **Python**: 遵循 PEP 8
- **文档字符串**: 使用 Google 风格
- **命名**: 使用清晰、描述性的名称
- **注释**: 解释复杂逻辑

#### 代码结构

```
your-feature/
├── src/
│   └── your_module.py
├── tests/
│   └── test_your_module.py
└── docs/
    └── your_feature.md
```

## 添加新平台爬虫

### 1. 创建爬虫类

在 `src/crawlers/` 创建新文件：

```python
from src.crawlers.base import BaseCrawler
from typing import List, Dict, Any

class NewPlatformCrawler(BaseCrawler):
    def __init__(self):
        super().__init__()
        self.platform_name = "NewPlatform"
        self.base_url = "https://api.newplatform.com"

    def fetch_hot_list(self, limit: int = 10) -> List[Dict[str, Any]]:
        """
        爬取热点内容

        Args:
            limit: 返回数量限制

        Returns:
            标准化的文章列表
        """
        try:
            # 实现爬取逻辑
            articles = self._fetch_data(limit)

            # 标准化输出
            return [
                self._standardize_output(
                    title=item['title'],
                    content=item['content'],
                    url=item['url'],
                    metrics={'views': item['views']},
                    tags=item.get('tags', []),
                    extra_data={}
                )
                for item in articles
            ]
        except Exception as e:
            self.logger.error(f"Failed to fetch: {e}")
            return []
```

### 2. 添加测试

在 `tests/` 创建测试文件：

```python
import unittest
from src.crawlers.newplatform import NewPlatformCrawler

class TestNewPlatformCrawler(unittest.TestCase):
    def setUp(self):
        self.crawler = NewPlatformCrawler()

    def test_fetch_hot_list(self):
        articles = self.crawler.fetch_hot_list(limit=5)
        self.assertGreater(len(articles), 0)
        self.assertIn('title', articles[0])
        self.assertIn('content', articles[0])
```

### 3. 更新文档

在相关文档中添加新平台说明。

## 添加新的 AI 提供商

### 1. 创建客户端

在 `src/analyzers/` 创建新文件：

```python
from src.utils.config import Config

class NewAIClient:
    def __init__(self, config: Config = None):
        self.config = config or Config()
        self.api_key = config.get('newai.api_key')

    def analyze_content(self, content, title, platform, url):
        # 实现分析逻辑
        pass

    def generate_content(self, reference_articles):
        # 实现生成逻辑
        pass
```

### 2. 注册到工厂

在 `src/analyzers/ai_factory.py` 中注册：

```python
def create_ai_client(config: Config = None):
    provider = config.get('ai_provider', 'claude').lower()

    if provider == 'newai':
        from .newai_client import NewAIClient
        return NewAIClient(config)
    # ... 其他提供商
```

### 3. 更新配置

在 `config/config.yaml` 添加：

```yaml
newai:
  api_key: "${NEWAI_API_KEY}"
  model: "model-name"
  temperature: 0.7
```

## 文档贡献

### 改进文档

1. 找到需要改进的文档
2. Fork 并编辑
3. 确保格式正确
4. 提交 PR

### 添加示例

- 添加使用示例
- 添加代码片段
- 添加截图

## 测试指南

### 运行测试

```bash
# 所有测试
python3 -m pytest tests/

# 特定测试
python3 tests/test_zhipuai_api.py

# 带覆盖率
python3 -m pytest --cov=src tests/
```

### 编写测试

- 使用 unittest 或 pytest
- 测试正常情况和边界情况
- Mock 外部依赖

## 发布流程

维护者会：

1. Review 代码
2. 测试功能
3. 合并到主分支
4. 更新版本号
5. 创建 Release

## 社区准则

- 尊重所有贡献者
- 建设性反馈
- 乐于助人
- 遵循项目准则

## 获取帮助

- 查看 Issues
- 查看 Discussions
- 查看 Wiki
- 联系维护者

## 许可

提交代码即表示你同意你的贡献将按照项目的许可证发布。

---

再次感谢你的贡献！🎉
