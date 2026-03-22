"""File publisher for exporting content to files."""
import os
import json
from pathlib import Path
from datetime import datetime
from typing import Dict, Any, List
from .publisher import BasePublisher, PublishStatus
from ..utils.logger import logger


class FilePublisher(BasePublisher):
    """Publisher that exports content to files (Markdown, JSON, etc.)."""

    def __init__(self, config: Dict[str, Any] = None):
        """
        Initialize file publisher.

        Args:
            config: Publisher configuration with output_dir
        """
        super().__init__(config)
        self.output_dir = config.get('output_dir', 'data/generated')
        self.default_format = config.get('format', 'md')  # md, json, or both

        # Create output directory if it doesn't exist
        Path(self.output_dir).mkdir(parents=True, exist_ok=True)

        logger.info(f"File publisher initialized: {self.output_dir}")

    def publish(self, content: Dict[str, Any]) -> Dict[str, Any]:
        """
        Publish content to file.

        Args:
            content: Content dictionary

        Returns:
            Result with file paths
        """
        try:
            title = content.get('title', 'untitled')
            safe_title = self._sanitize_filename(title)
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')

            files_created = []

            # Export to Markdown
            if self.default_format in ['md', 'both']:
                md_path = self._export_markdown(content, safe_title, timestamp)
                if md_path:
                    files_created.append(md_path)

            # Export to JSON
            if self.default_format in ['json', 'both']:
                json_path = self._export_json(content, safe_title, timestamp)
                if json_path:
                    files_created.append(json_path)

            if files_created:
                logger.info(f"Exported content to: {', '.join(files_created)}")
                return self._create_result(
                    status=PublishStatus.PUBLISHED,
                    url=files_created[0],
                    metadata={'files': files_created}
                )
            else:
                return self._create_result(
                    status=PublishStatus.FAILED,
                    error="No files were created"
                )

        except Exception as e:
            logger.error(f"Error publishing content to file: {e}")
            return self._create_result(
                status=PublishStatus.FAILED,
                error=str(e)
            )

    def validate_content(self, content: Dict[str, Any]) -> bool:
        """
        Validate content has required fields.

        Args:
            content: Content dictionary

        Returns:
            True if valid
        """
        if not content.get('title'):
            logger.warning("Content missing title")
            return False

        if not content.get('content'):
            logger.warning("Content missing body content")
            return False

        return True

    def _export_markdown(
        self,
        content: Dict[str, Any],
        safe_title: str,
        timestamp: str
    ) -> str:
        """
        Export content to Markdown file.

        Args:
            content: Content dictionary
            safe_title: Sanitized title for filename
            timestamp: Timestamp for filename

        Returns:
            File path if successful, None otherwise
        """
        try:
            filename = f"{timestamp}_{safe_title}.md"
            filepath = os.path.join(self.output_dir, filename)

            # Build markdown content
            md_lines = [
                f"# {content.get('title', 'Untitled')}",
                ""
            ]

            # Add metadata
            md_lines.extend([
                "**Tags:** " + ', '.join(content.get('tags', [])),
                "",
                f"**Generated:** {timestamp}",
                ""
            ])

            # Add rationale if available
            rationale = content.get('rationale', {})
            if rationale:
                md_lines.extend([
                    "## Rationale",
                    "",
                    f"- **Pattern Kept:** {rationale.get('pattern_kept', 'N/A')}",
                    f"- **Substance Changed:** {rationale.get('substance_changed', 'N/A')}",
                    f"- **Expected Appeal:** {rationale.get('expected_appeal', 'N/A')}",
                    ""
                ])

            # Add content
            md_lines.extend([
                "## Content",
                "",
                content.get('content', ''),
                ""
            ])

            # Write to file
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write('\n'.join(md_lines))

            return filepath

        except Exception as e:
            logger.error(f"Error exporting to Markdown: {e}")
            return None

    def _export_json(
        self,
        content: Dict[str, Any],
        safe_title: str,
        timestamp: str
    ) -> str:
        """
        Export content to JSON file.

        Args:
            content: Content dictionary
            safe_title: Sanitized title for filename
            timestamp: Timestamp for filename

        Returns:
            File path if successful, None otherwise
        """
        try:
            filename = f"{timestamp}_{safe_title}.json"
            filepath = os.path.join(self.output_dir, filename)

            # Add metadata
            export_data = {
                **content,
                'exported_at': timestamp,
                'format': 'json'
            }

            # Write to file
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(export_data, f, ensure_ascii=False, indent=2)

            return filepath

        except Exception as e:
            logger.error(f"Error exporting to JSON: {e}")
            return None

    def _sanitize_filename(self, filename: str) -> str:
        """
        Sanitize filename for safe file system usage.

        Args:
            filename: Original filename

        Returns:
            Sanitized filename
        """
        # Remove or replace unsafe characters
        unsafe_chars = ['<', '>', ':', '"', '/', '\\', '|', '?', '*']
        sanitized = filename

        for char in unsafe_chars:
            sanitized = sanitized.replace(char, '_')

        # Limit length
        if len(sanitized) > 100:
            sanitized = sanitized[:100]

        return sanitized.strip()
