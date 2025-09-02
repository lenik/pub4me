"""
Instagram publisher
"""

from typing import Dict, Any
from .base import BasePublisher, PublishResult

class InstagramPublisher(BasePublisher):
    """Publisher for Instagram"""
    
    @property
    def platform_name(self) -> str:
        return "instagram"
    
    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        self.access_token = config.get('access_token', '')
        self.business_account_id = config.get('business_account_id', '')
    
    def publish(self, content: str, metadata: Dict[str, Any]) -> PublishResult:
        """Publish Instagram post"""
        if not self.access_token or not self.business_account_id:
            return self._create_error_result('Missing access token or business account ID')
        
        # Instagram requires media (image/video) for posts
        # This is a placeholder implementation
        return self._create_error_result('Instagram publishing requires media upload - not implemented in text-only mode')
