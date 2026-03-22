# Multi-Platform Content Analysis & Automation System

An automated pipeline system for content analysis and generation that crawls hot content from Chinese social platforms, analyzes viral factors using Claude AI, stores results in Notion, and generates derivative content.

## Features

- 🔍 **Multi-Platform Crawling**: Supports Zhihu, Weibo, Xiaohongshu, Douyin, WeChat, and Toutiao
- 🧠 **AI-Powered Analysis**: Uses Claude to analyze viral factors and success patterns
- 💾 **Knowledge Base**: Stores structured analysis in Notion
- ✨ **Content Generation**: Generates derivative content based on successful patterns
- 👀 **Review Workflow**: Interactive CLI for content approval
- 📄 **File Export**: Exports content to Markdown and JSON formats

## Quick Start

### 1. Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Copy environment template
cp .env.example .env

# Edit .env and add your API keys
# CLAUDE_API_KEY=your_key_here
# NOTION_API_KEY=your_key_here
# NOTION_DATABASE_ID=your_id_here
```

### 2. Create Notion Database

Create a Notion database with the following properties:

- **Title** (title)
- **Platform** (select)
- **URL** (url)
- **Title Analysis** (text)
- **Content Structure** (text)
- **Emotional Value** (multi_select)
- **Tags** (multi_select)
- **Success Score** (number)
- **Target Audience** (text)
- **Collected At** (date)

### 3. Run the Pipeline

```bash
# Run complete pipeline
python main.py --full-pipeline

# Crawl only
python main.py --crawl-only --platforms zhihu weibo --limit 5

# Analyze only
python main.py --analyze-only --platforms zhihu

# Generate only (uses Notion data)
python main.py --generate-only
```

## Project Structure

```
src/
├── crawlers/       # Platform crawlers
│   ├── base.py
│   ├── zhihu.py
│   ├── weibo.py
│   └── ...
├── analyzers/      # Content analysis
│   ├── claude_client.py
│   └── content_analyzer.py
├── knowledge/      # Notion integration
│   └── notion_client.py
├── creators/       # Content generation
│   └── content_creator.py
├── publishers/     # Publishing & review
│   ├── review.py
│   ├── publisher.py
│   └── file_publisher.py
└── utils/          # Config & logging
    ├── config.py
    └── logger.py
config/             # YAML configs
logs/               # Log files
data/               # Sample data & exports
main.py             # CLI entry point
```

## Configuration

Edit `config/config.yaml` to customize:

- **Claude API settings**: model, max tokens
- **Notion integration**: database ID
- **Crawler settings**: enabled platforms, limits
- **Creation settings**: reference count, generation count
- **Publishing settings**: review requirement, output directory

## Pipeline Stages

1. **Crawl**: Fetch hot content from platforms
2. **Deduplicate**: Remove duplicate articles
3. **Analyze**: Use Claude to analyze viral factors
4. **Store**: Save analyses to Notion
5. **Generate**: Create new content from patterns
6. **Review**: Interactive approval workflow
7. **Publish**: Export to files (or platforms)

## Supported Platforms

| Platform | Status | Notes |
|----------|--------|-------|
| Zhihu | ✅ Working | Public API |
| Weibo | ✅ Working | Public API |
| Xiaohongshu | ⚠️ Limited | Needs API reverse engineering |
| Douyin | ⚠️ Limited | Needs API reverse engineering |
| WeChat | ⚠️ Limited | Needs HTML parsing |
| Toutiao | ⚠️ Limited | Needs HTML parsing |

## Usage Examples

```bash
# Full pipeline with all enabled platforms
python main.py --full-pipeline

# Crawl specific platforms
python main.py --crawl-only --platforms zhihu weibo

# Generate without review
python main.py --full-pipeline --no-review

# Skip publishing
python main.py --full-pipeline --skip-publish
```

## Output

Generated content is exported to `data/generated/` in both Markdown and JSON formats:

- `timestamp_title.md` - Human-readable article
- `timestamp_title.json` - Machine-readable data

## Logging

Logs are stored in `logs/`:
- `app.log` - All logs (rotated daily)
- `errors.log` - Errors only (kept 30 days)

## MVP Status

✅ **Implemented**:
- Multi-platform crawling (Zhihu, Weibo working)
- Claude AI content analysis
- Notion knowledge base integration
- Content generation from patterns
- Interactive review workflow
- File export (Markdown, JSON)
- Complete CLI with all modes

⚠️ **Limited**:
- Some platforms need API reverse engineering
- File export only (platform APIs not yet implemented)

🚧 **Future Enhancements**:
- Platform API publishers
- Scheduling/automation
- Advanced deduplication
- Visualization dashboard

## Troubleshooting

**Import errors**: Install dependencies with `pip install -r requirements.txt`

**API errors**: Check your API keys in `.env`

**Notion errors**: Verify database ID and property names match schema

**Empty crawlers**: Some platforms need additional implementation

## License

MIT License - See LICENSE file for details
