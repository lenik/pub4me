"""
VK Publisher - Russian social networking platform
"""

from ..base import BasePublisher
import requests
import json

class VKPublisher(BasePublisher):
    """Publisher for VK (ВКонтакте) - Russian social network"""
    
    def __init__(self, config):
        super().__init__(config)
        self.base_url = "https://api.vk.com/method"
        self.access_token = config.get('access_token', '')
        self.group_id = config.get('group_id', '')
        self.api_version = config.get('api_version', '5.131')
        
    def publish(self, title, content, **kwargs):
        """
        Publish to VK wall using VK API
        """
        try:
            if not self.access_token:
                return self._create_error_result("Missing VK access token")
            
            # VK API endpoint for wall posting
            url = f"{self.base_url}/wall.post"
            
            # Combine title and content
            vk_content = f"{title}\n\n{content}" if title else content
            
            params = {
                'access_token': self.access_token,
                'v': self.api_version,
                'message': vk_content,
                'from_group': 1 if self.group_id else 0
            }
            
            # Add group ID if posting to group
            if self.group_id:
                params['owner_id'] = f"-{self.group_id}"
            
            # Add attachments if provided
            if 'attachments' in kwargs:
                params['attachments'] = kwargs['attachments']
            
            response = self._make_request('POST', url, params=params)
            
            if response and response.status_code == 200:
                result = response.json()
                if 'response' in result:
                    post_id = result['response']['post_id']
                    owner_id = params.get('owner_id', 'me')
                    return self._create_success_result({
                        'platform': 'vk',
                        'post_id': post_id,
                        'url': f"https://vk.com/wall{owner_id}_{post_id}",
                        'message': 'Posted to VK successfully'
                    })
                else:
                    return self._create_error_result(f"VK API error: {result}")
            else:
                return self._create_error_result("Failed to post to VK")
                
        except Exception as e:
            return self._create_error_result(f"VK publishing failed: {str(e)}")
    
    def get_platform_name(self):
        return "VK"
    
    def get_character_limit(self):
        return 4096  # VK character limit
