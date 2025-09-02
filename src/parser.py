"""
Parser Module: Reads Markdown files and extracts metadata
"""

import re
from pathlib import Path
from typing import Dict, Any, Optional
from dataclasses import dataclass

@dataclass
class DocumentMetadata:
    """Document metadata structure"""
    title: str
    author: str
    date: str
    tags: str
    keywords: str
    platforms: str
    raw_metadata: Dict[str, Any]

class MarkdownParser:
    """Parses Markdown files with string literal front matter"""
    
    def __init__(self):
        self.frontmatter_pattern = re.compile(
            r'^---\s*\n(.*?)\n---\s*\n(.*)', 
            re.DOTALL | re.MULTILINE
        )
    
    def parse_file(self, file_path: str) -> tuple[DocumentMetadata, str]:
        """
        Parse a markdown file and extract metadata and content
        
        Args:
            file_path: Path to the markdown file
            
        Returns:
            Tuple of (metadata, content)
        """
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")
        
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        return self.parse_content(content)
    
    def parse_content(self, content: str) -> tuple[DocumentMetadata, str]:
        """
        Parse markdown content and extract metadata
        
        Args:
            content: Raw markdown content
            
        Returns:
            Tuple of (metadata, content)
        """
        match = self.frontmatter_pattern.match(content)
        
        if not match:
            raise ValueError("No front matter found in document")
        
        frontmatter_content = match.group(1)
        markdown_content = match.group(2).strip()
        
        # Parse string literal front matter
        raw_metadata = self._parse_frontmatter(frontmatter_content)
        
        # Validate required fields
        required_fields = ['title', 'author', 'date', 'platforms']
        for field in required_fields:
            if field not in raw_metadata:
                raise ValueError(f"Missing required field: {field}")
        
        metadata = DocumentMetadata(
            title=raw_metadata['title'],
            author=raw_metadata['author'],
            date=raw_metadata['date'],
            tags=raw_metadata.get('tags', ''),
            keywords=raw_metadata.get('keywords', ''),
            platforms=raw_metadata['platforms'],
            raw_metadata=raw_metadata
        )
        
        return metadata, markdown_content
    
    def _parse_frontmatter(self, frontmatter: str) -> Dict[str, str]:
        """
        Parse string literal front matter
        
        Args:
            frontmatter: Front matter content
            
        Returns:
            Dictionary of metadata
        """
        metadata = {}
        
        for line in frontmatter.strip().split('\n'):
            line = line.strip()
            if not line or ':' not in line:
                continue
                
            key, value = line.split(':', 1)
            key = key.strip()
            value = value.strip()
            
            metadata[key] = value
        
        return metadata
    
    def get_platforms_list(self, platforms_str: str) -> list[str]:
        """
        Convert platforms string to list
        
        Args:
            platforms_str: Comma-separated platform names
            
        Returns:
            List of platform names
        """
        if isinstance(platforms_str, list):
            return platforms_str
        
        return [p.strip() for p in platforms_str.split(',') if p.strip()]
