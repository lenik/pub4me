"""
WordPress publisher
"""

from typing import Dict, Any
from .base import BasePublisher, PublishResult

class WordPressPublisher(BasePublisher):
    """Publisher for WordPress.com"""
    
    @property
    def platform_name(self) -> str:
        return "wordpress"
    
    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        self.access_token = config.get('access_token', '')
        self.site_id = config.get('site_id', '')
    
    def publish(self, content: str, metadata: Dict[str, Any]) -> PublishResult:
        """Publish WordPress post"""
        if not self.access_token or not self.site_id:
            return self._create_error_result('Missing access token or site ID')
        
        url = f'https://public-api.wordpress.com/rest/v1.1/sites/{self.site_id}/posts/new'
        headers = {'Authorization': f'Bearer {self.access_token}'}
        
        data = {
            'title': metadata.get('title', 'Untitled'),
            'content': content,
            'status': 'publish',
            'format': 'standard'
        }
        
        try:
            response = self._make_request('POST', url, json=data, headers=headers)
            result_data = response.json()
            
            post_url = result_data.get('URL')
            return self._create_success_result(post_url, result_data)
        
        except Exception as e:
            return self._create_error_result(str(e))
