"""
Twitter/X publisher
"""

from typing import Dict, Any, Optional
import re
from .base import BasePublisher, PublishResult

class TwitterPublisher(BasePublisher):
    """Publisher for Twitter/X using API v2"""
    
    @property
    def platform_name(self) -> str:
        return "twitter"
    
    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        self.bearer_token = config.get('bearer_token', '')
        if self.bearer_token:
            self.session.headers.update({
                'Authorization': f'Bearer {self.bearer_token}'
            })
    
    def publish(self, content: str, metadata: Dict[str, Any]) -> PublishResult:
        """Publish tweet"""
        if not self.bearer_token:
            return self._create_error_result('Missing bearer token')
        
        url = 'https://api.twitter.com/2/tweets'
        data = {'text': content}
        
        try:
            response = self._make_request('POST', url, json=data)
            result_data = response.json()
            
            tweet_id = result_data.get('data', {}).get('id')
            tweet_url = f"https://twitter.com/user/status/{tweet_id}" if tweet_id else None
            
            return self._create_success_result(tweet_url, result_data)
        
        except Exception as e:
            return self._create_error_result(str(e))
