"""Claude AI client for content analysis and generation."""
import json
import anthropic
from typing import Dict, Any, Optional
from ..utils.config import Config
from ..utils.logger import logger


class ClaudeClient:
    """Wrapper for Anthropic Claude API."""

    def __init__(self, config: Config = None):
        """
        Initialize Claude client.

        Args:
            config: Configuration object (uses default if not provided)
        """
        if config is None:
            config = Config()

        self.config = config
        claude_config = config.claude

        self.client = anthropic.Anthropic(api_key=claude_config['api_key'])
        self.model = claude_config['model']
        self.max_tokens = claude_config['max_tokens']

        logger.info(f"Claude client initialized with model: {self.model}")

    def analyze_content(
        self,
        content: str,
        title: str,
        platform: str,
        url: str = ""
    ) -> Dict[str, Any]:
        """
        Analyze content using Claude AI.

        Args:
            content: Article content
            title: Article title
            platform: Platform name
            url: Article URL

        Returns:
            Analysis result as dictionary
        """
        prompt = f"""Analyze why this article went viral and identify its success factors.

Article Title: {title}
Platform: {platform}
Content: {content}
URL: {url}

Please analyze the following dimensions and output ONLY a valid JSON object (no markdown):

{{
  "title_analysis": {{
    "structure": "describe the title structure (e.g., question, how-to, list, emotional hook)",
    "keywords": ["keyword1", "keyword2", "keyword3"],
    "emotional_trigger": "what emotion does the title trigger",
    "characteristics": "length, punctuation, special patterns"
  }},
  "content_structure": {{
    "opening": "describe how the content opens (hook, story, data, question)",
    "body": "describe the main body structure (narrative, analytical, list-based, tutorial)",
    "conclusion": "describe how it concludes (call-to-action, open question, summary)",
    "key_sections": ["section1", "section2", "section3"]
  }},
  "emotional_value": {{
    "primary_emotions": ["emotion1", "emotion2"],
    "emotional_intensity": "low/medium/high",
    "emotional_arc": "describe the emotional journey"
  }},
  "spread_factors": {{
    "social_currency": "why would people share this (status, knowledge, identity)",
    "shareability": "what makes it easy to share",
    "talkability": "what makes it discussion-worthy",
    "practical_value": "useful information or insights"
  }},
  "target_audience": {{
    "demographics": "age, gender, occupation, interests",
    "pain_points": ["pain1", "pain2"],
    "aspirations": ["aspiration1", "aspiration2"]
  }},
  "key_tags": ["tag1", "tag2", "tag3", "tag4", "tag5"],
  "success_score": 8,
  "success_reasons": ["reason1", "reason2", "reason3"]
}}

Output ONLY the JSON object, nothing else."""

        try:
            logger.info(f"Analyzing content from {platform}: {title[:50]}...")

            response = self.client.messages.create(
                model=self.model,
                max_tokens=self.max_tokens,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )

            # Extract the response text
            response_text = response.content[0].text

            # Try to parse as JSON
            try:
                # Clean up the response - remove markdown code blocks if present
                if response_text.strip().startswith('```'):
                    # Remove markdown code blocks
                    lines = response_text.split('\n')
                    response_text = '\n'.join(line for line in lines if not line.strip().startswith('```'))
                    response_text = response_text.strip()

                analysis = json.loads(response_text)
                logger.info(f"Analysis complete, success score: {analysis.get('success_score', 'N/A')}")
                return analysis

            except json.JSONDecodeError as e:
                logger.error(f"Failed to parse Claude response as JSON: {e}")
                logger.debug(f"Response text: {response_text}")
                raise ValueError(f"Invalid JSON response from Claude: {e}")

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
        prompt = f"""Generate new content based on successful patterns from top-performing articles.

Reference Articles Analysis:
{analysis_summary}

Your task:
1. Keep the SUCCESSFUL PATTERNS (title structure, content structure, emotional triggers, spread factors)
2. Change the SUBSTANCE (new stories, examples, data, insights)
3. Make it ORIGINAL and VALUABLE

Output ONLY a valid JSON object (no markdown):
{{
  "title": "new title following the successful pattern",
  "content": "complete new article content with proper structure",
  "tags": ["tag1", "tag2", "tag3"],
  "rationale": {{
    "pattern_kept": "what successful pattern was maintained",
    "substance_changed": "what new angle or topic was introduced",
    "expected_appeal": "why this should resonate with the audience"
  }}
}}

Output ONLY the JSON object, nothing else."""

        try:
            logger.info(f"Generating content based on {reference_count} reference articles")

            response = self.client.messages.create(
                model=self.model,
                max_tokens=self.max_tokens,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )

            response_text = response.content[0].text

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
                logger.error(f"Failed to parse Claude response as JSON: {e}")
                logger.debug(f"Response text: {response_text}")
                raise ValueError(f"Invalid JSON response from Claude: {e}")

        except Exception as e:
            logger.error(f"Error generating content: {e}")
            raise

    def chat(self, message: str, system_prompt: str = None) -> str:
        """
        Simple chat interface with Claude.

        Args:
            message: User message
            system_prompt: Optional system prompt

        Returns:
            Claude's response
        """
        try:
            messages = [{"role": "user", "content": message}]

            if system_prompt:
                messages.insert(0, {"role": "system", "content": system_prompt})

            response = self.client.messages.create(
                model=self.model,
                max_tokens=self.max_tokens,
                messages=messages
            )

            return response.content[0].text

        except Exception as e:
            logger.error(f"Error in chat: {e}")
            raise
