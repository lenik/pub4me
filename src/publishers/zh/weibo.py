"""
Weibo Publisher - Chinese microblogging platform
"""

from ..base import BasePublisher
import requests
import json

class WeiboPublisher(BasePublisher):
    """Publisher for Weibo (微博) - Chinese microblogging platform"""
    
    def __init__(self, config):
        super().__init__(config)
        self.base_url = "https://api.weibo.com/2"
        self.app_key = config.get('app_key', '')
        self.app_secret = config.get('app_secret', '')
        self.access_token = config.get('access_token', '')
        
    def publish(self, title, content, **kwargs):
        """
        Publish to Weibo using Weibo API
        """
        try:
            if not self.access_token:
                return self._create_error_result("Missing Weibo access token")
            
            # Weibo API endpoint for posting
            url = f"{self.base_url}/statuses/update.json"
            
            # Combine title and content for Weibo post
            weibo_content = f"{title}\n\n{content}" if title else content
            
            # Weibo has a 140 character limit (in Chinese characters)
            if len(weibo_content) > 140:
                weibo_content = weibo_content[:137] + "..."
            
            data = {
                'access_token': self.access_token,
                'status': weibo_content
            }
            
            # Add image if provided
            if 'image_url' in kwargs:
                data['pic'] = kwargs['image_url']
            
            response = self._make_request('POST', url, data=data)
            
            if response and response.status_code == 200:
                result = response.json()
                return self._create_success_result({
                    'platform': 'weibo',
                    'post_id': result.get('id'),
                    'url': f"https://weibo.com/{result.get('user', {}).get('id')}/{result.get('id')}",
                    'message': 'Posted to Weibo successfully'
                })
            else:
                return self._create_error_result("Failed to post to Weibo")
                
        except Exception as e:
            return self._create_error_result(f"Weibo publishing failed: {str(e)}")
    
    def get_platform_name(self):
        return "Weibo"
    
    def get_character_limit(self):
        return 140  # Weibo character limit
