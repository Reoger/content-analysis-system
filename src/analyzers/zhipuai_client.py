"""智谱 AI (ZhipuAI) client for content analysis and generation."""
import json
from typing import Dict, Any, Optional
from zhipuai import ZhipuAI
from ..utils.config import Config
from ..utils.logger import logger


class ZhipuAIClient:
    """Wrapper for ZhipuAI (BigModel.cn) API."""

    def __init__(self, config: Config = None):
        """
        Initialize ZhipuAI client.

        Args:
            config: Configuration object (uses default if not provided)
        """
        if config is None:
            config = Config()

        self.config = config
        api_key = config.get('zhipuai.api_key', '')

        if not api_key:
            raise ValueError("ZhipuAI API key not found in config. Please set ZHIPUAI_API_KEY in .env")

        self.client = ZhipuAI(api_key=api_key)
        self.model = config.get('zhipuai.model', 'glm-4-flash')
        self.temperature = config.get('zhipuai.temperature', 0.7)

        logger.info(f"ZhipuAI client initialized with model: {self.model}")

    def analyze_content(
        self,
        content: str,
        title: str,
        platform: str,
        url: str = ""
    ) -> Dict[str, Any]:
        """
        Analyze content using ZhipuAI.

        Args:
            content: Article content
            title: Article title
            platform: Platform name
            url: Article URL

        Returns:
            Analysis result as dictionary
        """
        prompt = f"""分析为什么这篇文章会走红，并识别其成功因素。

文章标题：{title}
平台：{platform}
内容：{content}
链接：{url}

请分析以下维度，并只输出有效的 JSON 对象（不要 markdown）：

{{
  "title_analysis": {{
    "structure": "描述标题结构（如：疑问、如何、列表、情感钩子）",
    "keywords": ["关键词1", "关键词2", "关键词3"],
    "emotional_trigger": "标题触发了什么情感",
    "characteristics": "长度、标点、特殊模式"
  }},
  "content_structure": {{
    "opening": "描述内容如何开头（钩子、故事、数据、问题）",
    "body": "描述主体结构（叙事、分析、列表、教程）",
    "conclusion": "描述如何结尾（行动号召、开放问题、总结）",
    "key_sections": ["部分1", "部分2", "部分3"]
  }},
  "emotional_value": {{
    "primary_emotions": ["情感1", "情感2"],
    "emotional_intensity": "低/中/高",
    "emotional_arc": "描述情感旅程"
  }},
  "spread_factors": {{
    "social_currency": "人们为什么分享（地位、知识、身份）",
    "shareability": "什么让它易于分享",
    "talkability": "什么让它值得讨论",
    "practical_value": "有用信息或见解"
  }},
  "target_audience": {{
    "demographics": "年龄、性别、职业、兴趣",
    "pain_points": ["痛点1", "痛点2"],
    "aspirations": ["愿望1", "愿望2"]
  }},
  "key_tags": ["标签1", "标签2", "标签3", "标签4", "标签5"],
  "success_score": 8,
  "success_reasons": ["原因1", "原因2", "原因3"]
}}

只输出 JSON 对象，不要其他内容。"""

        try:
            logger.info(f"Using ZhipuAI to analyze content from {platform}: {title[:50]}...")

            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "user", "content": prompt}
                ],
                temperature=self.temperature,
                max_tokens=4096
            )

            # Extract response text
            response_text = response.choices[0].message.content

            # Try to parse as JSON
            try:
                # Clean up the response - remove markdown code blocks if present
                if response_text.strip().startswith('```'):
                    lines = response_text.split('\n')
                    response_text = '\n'.join(line for line in lines if not line.strip().startswith('```'))
                    response_text = response_text.strip()

                analysis = json.loads(response_text)
                logger.info(f"Analysis complete, success score: {analysis.get('success_score', 'N/A')}")
                return analysis

            except json.JSONDecodeError as e:
                logger.error(f"Failed to parse ZhipuAI response as JSON: {e}")
                logger.debug(f"Response text: {response_text}")
                raise ValueError(f"Invalid JSON response from ZhipuAI: {e}")

        except Exception as e:
            logger.error(f"Error analyzing content: {e}")
            raise

    def generate_content(
        self,
        analysis_summary: str,
        reference_count: int = 3
    ) -> Dict[str, Any]:
        """
        Generate new content based on successful patterns.

        Args:
            analysis_summary: Summary of reference article analyses
            reference_count: Number of reference articles

        Returns:
            Generated content as dictionary
        """
        prompt = f"""基于高性能文章的成功模式，生成新内容。

参考文章分析：
{analysis_summary}

你的任务：
1. 保持成功模式（标题结构、内容结构、情感触发、传播因素）
2. 改变内容（新故事、例子、数据、见解）
3. 使其原创且有价值

只输出有效的 JSON 对象（不要 markdown）：
{{
  "title": "遵循成功模式的新标题",
  "content": "具有适当结构的完整新文章内容",
  "tags": ["标签1", "标签2", "标签3"],
  "rationale": {{
    "pattern_kept": "保持了什么成功模式",
    "substance_changed": "引入了什么新角度或话题",
    "expected_appeal": "为什么这应该引起受众共鸣"
  }}
}}

只输出 JSON 对象，不要其他内容。"""

        try:
            logger.info(f"Using ZhipuAI to generate content based on {reference_count} reference articles")

            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "user", "content": prompt}
                ],
                temperature=self.temperature,
                max_tokens=4096
            )

            response_text = response.choices[0].message.content

            # Try to parse as JSON
            try:
                if response_text.strip().startswith('```'):
                    lines = response_text.split('\n')
                    response_text = '\n'.join(line for line in lines if not line.strip().startswith('```'))
                    response_text = response_text.strip()

                generated = json.loads(response_text)
                logger.info(f"Content generation complete: {generated.get('title', 'Untitled')}")
                return generated

            except json.JSONDecodeError as e:
                logger.error(f"Failed to parse ZhipuAI response as JSON: {e}")
                logger.debug(f"Response text: {response_text}")
                raise ValueError(f"Invalid JSON response from ZhipuAI: {e}")

        except Exception as e:
            logger.error(f"Error generating content: {e}")
            raise

    def chat(self, message: str, system_prompt: str = None) -> str:
        """
        Simple chat interface with ZhipuAI.

        Args:
            message: User message
            system_prompt: Optional system prompt

        Returns:
            ZhipuAI's response
        """
        try:
            messages = [{"role": "user", "content": message}]

            if system_prompt:
                messages.insert(0, {"role": "system", "content": system_prompt})

            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=self.temperature
            )

            return response.choices[0].message.content

        except Exception as e:
            logger.error(f"Error in chat: {e}")
            raise
