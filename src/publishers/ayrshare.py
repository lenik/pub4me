"""
Ayrshare publisher (third-party service)
"""

from typing import Dict, Any
from .base import BasePublisher, PublishResult

class AyrsharePublisher(BasePublisher):
    """Publisher for Ayrshare (third-party multi-platform service)"""
    
    @property
    def platform_name(self) -> str:
        return "ayrshare"
    
    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        self.api_key = config.get('api_key', '')
        if self.api_key:
            self.session.headers.update({
                'Authorization': f'Bearer {self.api_key}',
                'Content-Type': 'application/json'
            })
    
    def publish(self, content: str, metadata: Dict[str, Any]) -> PublishResult:
        """Publish via Ayrshare"""
        if not self.api_key:
            return self._create_error_result('Missing API key')
        
        url = 'https://app.ayrshare.com/api/post'
        data = {
            'post': content,
            'platforms': ['twitter', 'facebook', 'linkedin'],  # Default platforms
            'mediaUrls': []
        }
        
        try:
            response = self._make_request('POST', url, json=data)
            result_data = response.json()
            
            if result_data.get('status') == 'success':
                return self._create_success_result('Ayrshare multi-platform post', result_data)
            else:
                return self._create_error_result(result_data.get('message', 'Unknown error'))
        
        except Exception as e:
            return self._create_error_result(str(e))
