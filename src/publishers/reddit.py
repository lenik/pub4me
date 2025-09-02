"""
Reddit publisher
"""

import requests
from typing import Dict, Any
from .base import BasePublisher, PublishResult

class RedditPublisher(BasePublisher):
    """Publisher for Reddit"""
    
    @property
    def platform_name(self) -> str:
        return "reddit"
    
    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        self.client_id = config.get('client_id', '')
        self.client_secret = config.get('client_secret', '')
        self.username = config.get('username', '')
        self.password = config.get('password', '')
        self.access_token = None
        
        if all([self.client_id, self.client_secret, self.username, self.password]):
            self._authenticate()
    
    def _authenticate(self):
        """Authenticate with Reddit API"""
        auth = requests.auth.HTTPBasicAuth(self.client_id, self.client_secret)
        data = {
            'grant_type': 'password',
            'username': self.username,
            'password': self.password
        }
        headers = {'User-Agent': 'Pub4Me/1.0'}
        
        try:
            response = requests.post('https://www.reddit.com/api/v1/access_token',
                                   auth=auth, data=data, headers=headers)
            response.raise_for_status()
            token_data = response.json()
            self.access_token = token_data['access_token']
            
            self.session.headers.update({
                'Authorization': f'Bearer {self.access_token}'
            })
        except Exception as e:
            logger.error(f"Reddit authentication failed: {e}")
    
    def publish(self, content: str, metadata: Dict[str, Any]) -> PublishResult:
        """Publish Reddit post"""
        if not self.access_token:
            return self._create_error_result('Authentication failed')
        
        # This is a simplified example - actual implementation would need subreddit selection
        subreddit = metadata.get('subreddit', 'test')  # Default to test subreddit
        
        url = 'https://oauth.reddit.com/api/submit'
        data = {
            'sr': subreddit,
            'kind': 'self',
            'title': metadata.get('title', 'Untitled'),
            'text': content,
            'api_type': 'json'
        }
        
        try:
            response = self._make_request('POST', url, data=data)
            result_data = response.json()
            
            if result_data.get('json', {}).get('errors'):
                error_msg = str(result_data['json']['errors'])
                return self._create_error_result(error_msg)
            
            post_url = result_data.get('json', {}).get('data', {}).get('url')
            return self._create_success_result(post_url, result_data)
        
        except Exception as e:
            return self._create_error_result(str(e))
