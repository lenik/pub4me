"""
Mastodon publisher
"""

from typing import Dict, Any, Optional
import re
from .base import BasePublisher, PublishResult

class MastodonPublisher(BasePublisher):
    """Publisher for Mastodon"""
    
    @property
    def platform_name(self) -> str:
        return "mastodon"
    
    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        self.instance = config.get('instance', 'https://mastodon.social')
        self.access_token = config.get('access_token', '')
        if self.access_token:
            self.session.headers.update({
                'Authorization': f'Bearer {self.access_token}'
            })
    
    def publish(self, content: str, metadata: Dict[str, Any]) -> PublishResult:
        """Publish Mastodon toot"""
        if not self.access_token:
            return self._create_error_result('Missing access token')
        
        url = f'{self.instance}/api/v1/statuses'
        data = {
            'status': content,
            'visibility': 'public'
        }
        
        try:
            response = self._make_request('POST', url, json=data)
            result_data = response.json()
            
            toot_url = result_data.get('url')
            return self._create_success_result(toot_url, result_data)
        
        except Exception as e:
            return self._create_error_result(str(e))
