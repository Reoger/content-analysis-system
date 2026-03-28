# 智谱 AI 集成说明

## ✅ 已完成集成

系统已经成功集成智谱 AI (BigModel.cn)，现在支持两种 AI 提供商：

- **ZhipuAI** (智谱AI) - 推荐中国用户使用
- **Claude AI** - Anthropic 的 Claude

## 🚀 快速开始

### 1. 获取智谱 AI API Key

1. 访问：https://bigmodel.cn/usercenter/proj-mgmt/apikeys
2. 注册/登录账号
3. 点击 "创建新的 API Key"
4. 复制生成的 API Key

### 2. 配置系统

编辑 `.env` 文件：

```bash
# 使用智谱 AI
AI_PROVIDER=zhipuai
ZHIPUAI_API_KEY=你的实际API密钥

# Notion 配置（如果需要）
NOTION_API_KEY=your_key_here
NOTION_DATABASE_ID=your_id_here
```

### 3. 测试系统

```bash
# 测试智谱 AI 集成
python3 test_zhipuai.py

# 运行完整流程测试
python3 test_pipeline.py

# 查看帮助
python3 main.py --help
```

## 📊 可用的模型

在 `config/config.yaml` 中可以选择不同的智谱模型：

```yaml
zhipuai:
  model: "glm-4-flash"  # 推荐：速度快，性价比高
  # 可选模型：
  # - glm-4-flash     (最快，推荐)
  # - glm-4           (标准版)
  # - glm-4-plus      (最强版)
  temperature: 0.7
```

## 💰 价格对比

| 提供商 | 模型 | 价格 (约) | 推荐场景 |
|--------|------|----------|----------|
| **智谱 AI** | glm-4-flash | ¥0.1/千tokens | 日常使用，性价比高 |
| **智谱 AI** | glm-4 | ¥0.5/千tokens | 复杂分析 |
| **智谱 AI** | glm-4-plus | ¥1/千tokens | 最高质量 |
| **Claude** | claude-3-5-sonnet | $3/百万tokens | 国际用户 |

## 🔧 切换 AI 提供商

在 `config/config.yaml` 中修改：

```yaml
# 使用智谱 AI
ai_provider: "zhipuai"

# 或使用 Claude
# ai_provider: "claude"
```

## 📝 使用示例

### 示例 1：分析内容

```bash
# 使用智谱 AI 分析文章
python3 main.py --analyze-only --platforms zhihu --limit 2
```

### 示例 2：生成内容

```bash
# 从 Notion 知识库生成新内容
python3 main.py --generate-only
```

### 示例 3：完整流程

```bash
# 爬取 → 分析 → 存储 → 生成 → 审核 → 发布
python3 main.py --full-pipeline --platforms zhihu --limit 3
```

## ✨ 特性

- ✅ 完全兼容现有代码
- ✅ 自动根据配置选择 AI 提供商
- ✅ 支持内容分析和生成
- ✅ JSON 格式输出，结构化数据
- ✅ 中英文双语支持

## 🛠️ 技术细节

**文件变更：**
- 新增 `src/analyzers/zhipuai_client.py` - 智谱 AI 客户端
- 新增 `src/analyzers/ai_factory.py` - AI 客户端工厂
- 更新 `src/analyzers/content_analyzer.py` - 支持多 AI
- 更新 `src/creators/content_creator.py` - 支持多 AI
- 更新 `config/config.yaml` - 添加智谱配置
- 更新 `.env.example` - 添加环境变量模板

**接口兼容：**
- ZhipuAIClient 和 ClaudeClient 实现相同的接口
- 方法：`analyze_content()`, `generate_content()`, `chat()`
- 输出格式：JSON 对象，结构一致

## 🐛 故障排除

### 问题 1：ImportError

```bash
# 重新安装依赖
pip3 install -r requirements.txt
```

### 问题 2：API Key 错误

- 检查 `.env` 文件中的 API key 是否正确
- 确认 API key 已激活且有余额
- 检查是否设置了 `AI_PROVIDER=zhipuai`

### 问题 3：模型不可用

- 检查 `config/config.yaml` 中的模型名称
- 推荐使用 `glm-4-flash`（稳定且快速）

## 📚 相关文档

- [智谱 AI 官方文档](https://open.bigmodel.cn/dev/api)
- [项目 README](README.md)
- [配置文件](config/config.yaml)

## 🎉 总结

现在你可以使用智谱 AI 进行内容分析和生成，享受：

- 🇨🇳 国内访问速度快
- 💰 价格更实惠
- 🚀 响应速度快
- 🌏 中文理解能力强
