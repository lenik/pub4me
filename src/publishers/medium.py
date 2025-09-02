"""
Medium publisher
"""

from typing import Dict, Any
from .base import BasePublisher, PublishResult

class MediumPublisher(BasePublisher):
    """Publisher for Medium"""
    
    @property
    def platform_name(self) -> str:
        return "medium"
    
    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        self.integration_token = config.get('integration_token', '')
        if self.integration_token:
            self.session.headers.update({
                'Authorization': f'Bearer {self.integration_token}'
            })
    
    def publish(self, content: str, metadata: Dict[str, Any]) -> PublishResult:
        """Publish Medium article"""
        if not self.integration_token:
            return self._create_error_result('Missing integration token')
        
        try:
            # Get user ID first
            user_response = self._make_request('GET', 'https://api.medium.com/v1/me')
            user_data = user_response.json()
            user_id = user_data['data']['id']
            
            # Publish article
            url = f'https://api.medium.com/v1/users/{user_id}/posts'
            data = {
                'title': metadata.get('title', 'Untitled'),
                'contentFormat': 'html',
                'content': content,
                'publishStatus': 'public',
                'tags': [tag.strip() for tag in metadata.get('tags', '').split(',') if tag.strip()][:5]  # Max 5 tags
            }
            
            response = self._make_request('POST', url, json=data)
            result_data = response.json()
            
            article_url = result_data.get('data', {}).get('url')
            return self._create_success_result(article_url, result_data)
        
        except Exception as e:
            return self._create_error_result(str(e))
