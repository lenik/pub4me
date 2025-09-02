"""
TikTok publisher
"""

from typing import Dict, Any
from .base import BasePublisher, PublishResult

class TikTokPublisher(BasePublisher):
    """Publisher for TikTok"""
    
    @property
    def platform_name(self) -> str:
        return "tiktok"
    
    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        self.access_token = config.get('access_token', '')
    
    def publish(self, content: str, metadata: Dict[str, Any]) -> PublishResult:
        """Publish TikTok video"""
        if not self.access_token:
            return self._create_error_result('Missing access token')
        
        # TikTok requires video content for posts
        return self._create_error_result('TikTok publishing requires video upload - not implemented in text-only mode')
