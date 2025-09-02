"""
Facebook publisher
"""

from typing import Dict, Any
from .base import BasePublisher, PublishResult

class FacebookPublisher(BasePublisher):
    """Publisher for Facebook"""
    
    @property
    def platform_name(self) -> str:
        return "facebook"
    
    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        self.access_token = config.get('access_token', '')
        self.page_id = config.get('page_id', '')
    
    def publish(self, content: str, metadata: Dict[str, Any]) -> PublishResult:
        """Publish Facebook post"""
        if not self.access_token:
            return self._create_error_result('Missing access token')
        
        url = f'https://graph.facebook.com/v18.0/{self.page_id}/feed'
        data = {
            'message': content,
            'access_token': self.access_token
        }
        
        try:
            response = self._make_request('POST', url, data=data)
            result_data = response.json()
            
            post_id = result_data.get('id')
            post_url = f"https://facebook.com/{post_id}" if post_id else None
            
            return self._create_success_result(post_url, result_data)
        
        except Exception as e:
            return self._create_error_result(str(e))
