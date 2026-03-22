"""Configuration loader for the content analysis system."""
import os
import yaml
from pathlib import Path
from dotenv import load_dotenv
from typing import Dict, Any


class Config:
    """Configuration manager with YAML and environment variable support."""

    def __init__(self, config_path: str = None, env_path: str = None):
        """
        Initialize configuration.

        Args:
            config_path: Path to config.yaml (default: config/config.yaml)
            env_path: Path to .env file (default: .env)
        """
        # Load environment variables
        load_dotenv(env_path or '.env')

        # Load YAML config
        config_path = config_path or 'config/config.yaml'
        with open(config_path, 'r', encoding='utf-8') as f:
            self._config = yaml.safe_load(f)

    def get(self, key: str, default: Any = None) -> Any:
        """
        Get configuration value by dot-separated key.

        Args:
            key: Dot-separated key (e.g., 'claude.api_key')
            default: Default value if key not found

        Returns:
            Configuration value or default
        """
        keys = key.split('.')
        value = self._config

        for k in keys:
            if isinstance(value, dict):
                value = value.get(k)
            else:
                return default

        # Expand environment variables
        if isinstance(value, str) and value.startswith('${') and value.endswith('}'):
            env_var = value[2:-1]
            value = os.getenv(env_var, default)

        return value

    @property
    def claude(self) -> Dict[str, Any]:
        """Claude API configuration."""
        return {
            'api_key': self.get('claude.api_key'),
            'model': self.get('claude.model', 'claude-3-5-sonnet-20241022'),
            'max_tokens': self.get('claude.max_tokens', 4096)
        }

    @property
    def notion(self) -> Dict[str, Any]:
        """Notion API configuration."""
        return {
            'api_key': self.get('notion.api_key'),
            'database_id': self.get('notion.database_id')
        }

    @property
    def crawlers(self) -> Dict[str, Any]:
        """Crawler configurations."""
        return self._config.get('crawlers', {})

    @property
    def creation(self) -> Dict[str, Any]:
        """Content creation configuration."""
        return self._config.get('creation', {})

    @property
    def publishing(self) -> Dict[str, Any]:
        """Publishing configuration."""
        return self._config.get('publishing', {})

    def get_crawler_config(self, platform: str) -> Dict[str, Any]:
        """Get configuration for a specific platform crawler."""
        return self._config.get('crawlers', {}).get(platform, {})

    def is_crawler_enabled(self, platform: str) -> bool:
        """Check if a platform crawler is enabled."""
        config = self.get_crawler_config(platform)
        return config.get('enabled', False)

    def get_crawler_limit(self, platform: str) -> int:
        """Get the limit for a platform crawler."""
        config = self.get_crawler_config(platform)
        return config.get('limit', 10)
