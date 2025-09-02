"""
Blogger publisher
"""

from typing import Dict, Any
from .base import BasePublisher, PublishResult

class BloggerPublisher(BasePublisher):
    """Publisher for Blogger"""
    
    @property
    def platform_name(self) -> str:
        return "blogger"
    
    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        self.api_key = config.get('api_key', '')
        self.blog_id = config.get('blog_id', '')
    
    def publish(self, content: str, metadata: Dict[str, Any]) -> PublishResult:
        """Publish Blogger post"""
        if not self.api_key or not self.blog_id:
            return self._create_error_result('Missing API key or blog ID')
        
        url = f'https://www.googleapis.com/blogger/v3/blogs/{self.blog_id}/posts'
        params = {'key': self.api_key}
        
        data = {
            'title': metadata.get('title', 'Untitled'),
            'content': content
        }
        
        try:
            response = self._make_request('POST', url, json=data, params=params)
            result_data = response.json()
            
            post_url = result_data.get('url')
            return self._create_success_result(post_url, result_data)
        
        except Exception as e:
            return self._create_error_result(str(e))
