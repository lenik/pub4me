"""
Formatter Module: Converts Markdown to platform-specific formats
"""

import markdown
import re
from typing import Dict, Any
from abc import ABC, abstractmethod

class BaseFormatter(ABC):
    """Base class for platform formatters"""
    
    @abstractmethod
    def format(self, content: str, metadata: Dict[str, Any]) -> str:
        """Format content for specific platform"""
        pass

class TwitterFormatter(BaseFormatter):
    """Formatter for Twitter/X posts"""
    
    def __init__(self, max_length: int = 280):
        self.max_length = max_length
    
    def format(self, content: str, metadata: Dict[str, Any]) -> str:
        """Format content for Twitter"""
        # Remove markdown formatting
        text = self._strip_markdown(content)
        
        # Add title if it fits
        title = metadata.get('title', '')
        if title:
            text = f"{title}\n\n{text}"
        
        # Truncate if too long
        if len(text) > self.max_length:
            text = text[:self.max_length-3] + "..."
        
        return text
    
    def _strip_markdown(self, content: str) -> str:
        """Remove markdown formatting"""
        # Remove headers
        content = re.sub(r'^#+\s+', '', content, flags=re.MULTILINE)
        # Remove bold/italic
        content = re.sub(r'\*\*([^*]+)\*\*', r'\1', content)
        content = re.sub(r'\*([^*]+)\*', r'\1', content)
        # Remove links but keep text
        content = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', content)
        return content.strip()

class MediumFormatter(BaseFormatter):
    """Formatter for Medium posts"""
    
    def format(self, content: str, metadata: Dict[str, Any]) -> str:
        """Format content for Medium (HTML)"""
        # Convert markdown to HTML
        md = markdown.Markdown(extensions=['extra', 'codehilite'])
        html_content = md.convert(content)
        
        # Add title as H1
        title = metadata.get('title', '')
        if title:
            html_content = f"<h1>{title}</h1>\n{html_content}"
        
        return html_content

class MastodonFormatter(BaseFormatter):
    """Formatter for Mastodon posts"""
    
    def __init__(self, max_length: int = 500):
        self.max_length = max_length
    
    def format(self, content: str, metadata: Dict[str, Any]) -> str:
        """Format content for Mastodon (supports markdown)"""
        title = metadata.get('title', '')
        tags = metadata.get('tags', '')
        
        # Add title
        if title:
            content = f"# {title}\n\n{content}"
        
        # Add hashtags
        if tags:
            hashtags = ' '.join([f"#{tag.strip()}" for tag in tags.split(',')])
            content = f"{content}\n\n{hashtags}"
        
        # Truncate if too long
        if len(content) > self.max_length:
            content = content[:self.max_length-3] + "..."
        
        return content

class RedditFormatter(BaseFormatter):
    """Formatter for Reddit posts"""
    
    def format(self, content: str, metadata: Dict[str, Any]) -> str:
        """Format content for Reddit (markdown native)"""
        return content  # Reddit supports markdown natively

class LinkedInFormatter(BaseFormatter):
    """Formatter for LinkedIn posts"""
    
    def format(self, content: str, metadata: Dict[str, Any]) -> str:
        """Format content for LinkedIn"""
        # Strip markdown but keep structure
        text = self._format_for_linkedin(content)
        
        title = metadata.get('title', '')
        if title:
            text = f"{title}\n\n{text}"
        
        return text
    
    def _format_for_linkedin(self, content: str) -> str:
        """Format markdown for LinkedIn"""
        # Convert headers to bold text
        content = re.sub(r'^#+\s+(.+)$', r'**\1**', content, flags=re.MULTILINE)
        # Keep bold/italic as is (LinkedIn supports basic formatting)
        return content

class FacebookFormatter(BaseFormatter):
    """Formatter for Facebook posts"""
    
    def format(self, content: str, metadata: Dict[str, Any]) -> str:
        """Format content for Facebook"""
        # Similar to LinkedIn but simpler
        text = self._strip_markdown_simple(content)
        
        title = metadata.get('title', '')
        if title:
            text = f"{title}\n\n{text}"
        
        return text
    
    def _strip_markdown_simple(self, content: str) -> str:
        """Simple markdown stripping for Facebook"""
        # Remove headers
        content = re.sub(r'^#+\s+', '', content, flags=re.MULTILINE)
        # Remove formatting
        content = re.sub(r'\*\*([^*]+)\*\*', r'\1', content)
        content = re.sub(r'\*([^*]+)\*', r'\1', content)
        return content.strip()

class FormatterFactory:
    """Factory for creating platform-specific formatters"""
    
    _formatters = {
        'twitter': TwitterFormatter,
        'x': TwitterFormatter,
        'medium': MediumFormatter,
        'mastodon': MastodonFormatter,
        'reddit': RedditFormatter,
        'linkedin': LinkedInFormatter,
        'facebook': FacebookFormatter,
    }
    
    @classmethod
    def get_formatter(cls, platform: str) -> BaseFormatter:
        """Get formatter for specific platform"""
        platform_lower = platform.lower()
        
        if platform_lower not in cls._formatters:
            # Default to a simple text formatter
            return TwitterFormatter()
        
        return cls._formatters[platform_lower]()
    
    @classmethod
    def get_supported_platforms(cls) -> list[str]:
        """Get list of supported platforms"""
        return list(cls._formatters.keys())
