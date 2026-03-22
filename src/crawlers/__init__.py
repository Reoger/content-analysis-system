"""Platform crawlers for the content analysis system."""
from .base import BaseCrawler
from .zhihu import ZhihuCrawler
from .weibo import WeiboCrawler
from .xiaohongshu import XiaohongshuCrawler
from .douyin import DouyinCrawler
from .wechat import WeChatCrawler
from .toutiao import ToutiaoCrawler

__all__ = [
    'BaseCrawler',
    'ZhihuCrawler',
    'WeiboCrawler',
    'XiaohongshuCrawler',
    'DouyinCrawler',
    'WeChatCrawler',
    'ToutiaoCrawler'
]

# Platform name to crawler class mapping
CRAWLER_MAP = {
    'zhihu': ZhihuCrawler,
    'weibo': WeiboCrawler,
    'xiaohongshu': XiaohongshuCrawler,
    'douyin': DouyinCrawler,
    'wechat': WeChatCrawler,
    'toutiao': ToutiaoCrawler
}
