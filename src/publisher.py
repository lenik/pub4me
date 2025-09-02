"""
Publishing Module: Plugin-based publishing system for various platforms
"""

import time
import logging
from typing import Dict, Any, Optional
from .publishers import (
    BasePublisher, PublishResult,
    TwitterPublisher, MediumPublisher, MastodonPublisher, RedditPublisher,
    LinkedInPublisher, FacebookPublisher, InstagramPublisher, PinterestPublisher,
    TikTokPublisher, YouTubePublisher, TelegramPublisher, WordPressPublisher,
    SubstackPublisher, SquarespacePublisher, WixPublisher, BloggerPublisher,
    HubPagesPublisher, BufferPublisher, AyrsharePublisher, HootsuitePublisher
)

logger = logging.getLogger(__name__)

class PublisherFactory:
    """Factory for creating platform-specific publishers"""
    
    _publishers = {
        'twitter': TwitterPublisher,
        'x': TwitterPublisher,
        'medium': MediumPublisher,
        'mastodon': MastodonPublisher,
        'reddit': RedditPublisher,
        'linkedin': LinkedInPublisher,
        'facebook': FacebookPublisher,
        'instagram': InstagramPublisher,
        'pinterest': PinterestPublisher,
        'tiktok': TikTokPublisher,
        'youtube': YouTubePublisher,
        'telegram': TelegramPublisher,
        'wordpress': WordPressPublisher,
        'substack': SubstackPublisher,
        'squarespace': SquarespacePublisher,
        'wix': WixPublisher,
        'blogger': BloggerPublisher,
        'hubpages': HubPagesPublisher,
        'buffer': BufferPublisher,
        'ayrshare': AyrsharePublisher,
        'hootsuite': HootsuitePublisher,
    }
    
    @classmethod
    def get_publisher(cls, platform: str, config: Dict[str, Any]) -> Optional[BasePublisher]:
        """Get publisher for specific platform"""
        platform_lower = platform.lower()
        
        if platform_lower not in cls._publishers:
            logger.warning(f"No publisher available for platform: {platform}")
            return None
        
        return cls._publishers[platform_lower](config)
    
    @classmethod
    def get_supported_platforms(cls) -> list[str]:
        """Get list of supported platforms"""
        return list(cls._publishers.keys())
    
    @classmethod
    def register_publisher(cls, platform: str, publisher_class: type):
        """Register a new publisher plugin"""
        cls._publishers[platform.lower()] = publisher_class

class PublishingManager:
    """Manages the publishing process across multiple platforms"""
    
    def __init__(self, config_manager, logger_manager, status_manager):
        self.config = config_manager
        self.logger = logger_manager
        self.status_manager = status_manager
    
    def publish_to_platform(self, platform: str, content: str, metadata: Dict[str, Any], 
                           filename: str) -> PublishResult:
        """Publish content to a specific platform"""
        platform_config = self.config.get_platform_config(platform)
        
        if not self.config.is_platform_enabled(platform):
            result = PublishResult(
                success=False,
                platform=platform,
                error=f"Platform {platform} is not enabled"
            )
        else:
            publisher = PublisherFactory.get_publisher(platform, platform_config)
            if publisher:
                result = publisher.publish(content, metadata)
            else:
                result = PublishResult(
                    success=False,
                    platform=platform,
                    error=f"No publisher available for {platform}"
                )
        
        # Log the result
        status = "SUCCESS" if result.success else "FAILED"
        self.logger.log_publish_attempt(
            filename=filename,
            platform=platform,
            status=status,
            url=result.url,
            error=result.error
        )
        
        return result
    
    def publish_to_multiple_platforms(self, platforms: list[str], content_map: Dict[str, str], 
                                    metadata: Dict[str, Any], filename: str) -> Dict[str, PublishResult]:
        """Publish to multiple platforms"""
        results = {}
        
        for platform in platforms:
            if platform in content_map:
                content = content_map[platform]
                result = self.publish_to_platform(platform, content, metadata, filename)
                results[platform] = result
                
                # Add delay between requests to be respectful
                time.sleep(1)
        
        return results
