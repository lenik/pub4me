"""
Tistory Publisher - Korean blogging platform by Kakao
"""

from ..base import BasePublisher
import requests
import json

class TistoryPublisher(BasePublisher):
    """Publisher for Tistory (티스토리) - Kakao's blogging platform"""
    
    def __init__(self, config):
        super().__init__(config)
        self.base_url = "https://www.tistory.com/apis"
        self.client_id = config.get('client_id', '')
        self.client_secret = config.get('client_secret', '')
        self.access_token = config.get('access_token', '')
        self.blog_name = config.get('blog_name', '')
        
    def publish(self, title, content, **kwargs):
        """
        Publish to Tistory blog using Tistory API
        """
        try:
            if not all([self.access_token, self.blog_name]):
                return self._create_error_result("Missing Tistory credentials")
            
            # Tistory API endpoint for posting
            url = f"{self.base_url}/post/write"
            
            data = {
                'access_token': self.access_token,
                'blogName': self.blog_name,
                'title': title,
                'content': content,
                'visibility': kwargs.get('visibility', '3'),  # 0:비공개, 1:보호, 3:발행
                'category': kwargs.get('category', '0'),
                'published': kwargs.get('published', ''),
                'slogan': kwargs.get('slogan', ''),
                'tag': kwargs.get('tags', ''),
                'acceptComment': kwargs.get('accept_comment', '1'),
                'password': kwargs.get('password', '')
            }
            
            response = self._make_request('POST', url, data=data)
            
            if response and response.status_code == 200:
                result = response.json()
                if result.get('tistory', {}).get('status') == '200':
                    return self._create_success_result({
                        'platform': 'tistory',
                        'post_id': result['tistory']['postId'],
                        'url': result['tistory']['url'],
                        'message': 'Posted to Tistory successfully'
                    })
                else:
                    return self._create_error_result(f"Tistory API error: {result}")
            else:
                return self._create_error_result("Failed to post to Tistory")
                
        except Exception as e:
            return self._create_error_result(f"Tistory publishing failed: {str(e)}")
    
    def get_platform_name(self):
        return "Tistory"
    
    def get_character_limit(self):
        return 50000  # Tistory supports long-form content
