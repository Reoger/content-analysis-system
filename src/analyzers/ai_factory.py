"""AI client factory for supporting multiple AI providers."""
from ..utils.config import Config
from ..utils.logger import logger


def create_ai_client(config: Config = None):
    """
    Create AI client based on configuration.

    Args:
        config: Configuration object

    Returns:
        AI client instance (ClaudeClient or ZhipuAIClient)
    """
    if config is None:
        config = Config()

    provider = config.get('ai_provider', 'claude').lower()

    logger.info(f"Creating AI client for provider: {provider}")

    if provider == 'zhipuai':
        try:
            from .zhipuai_client import ZhipuAIClient
            return ZhipuAIClient(config)
        except ImportError as e:
            logger.error(f"Failed to import ZhipuAI: {e}")
            logger.error("Please install: pip install zhipuai")
            raise
    elif provider == 'claude':
        try:
            from .claude_client import ClaudeClient
            return ClaudeClient(config)
        except ImportError as e:
            logger.error(f"Failed to import Claude: {e}")
            logger.error("Please install: pip install anthropic")
            raise
    else:
        raise ValueError(f"Unknown AI provider: {provider}. Supported: claude, zhipuai")
