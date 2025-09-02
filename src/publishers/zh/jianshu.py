"""
Jianshu Publisher - Chinese writing and blogging platform
"""

from ..base import BasePublisher
import requests
import json

class JianshuPublisher(BasePublisher):
    """Publisher for Jianshu (简书) - Chinese writing platform"""
    
    def __init__(self, config):
        super().__init__(config)
        self.base_url = "https://www.jianshu.com"
        self.access_token = config.get('access_token', '')
        self.user_id = config.get('user_id', '')
        
    def publish(self, title, content, **kwargs):
        """
        Publish to Jianshu
        Note: Jianshu does not have a public API for content creation
        """
        try:
            # Jianshu doesn't provide public API for content creation
            # Content creation requires web interface
            
            return self._create_error_result(
                "Jianshu content creation requires web interface access",
                details={
                    'platform': 'jianshu',
                    'reason': 'No public API available',
                    'suggestion': 'Use web automation for article publishing'
                }
            )
            
        except Exception as e:
            return self._create_error_result(f"Jianshu publishing failed: {str(e)}")
    
    def get_platform_name(self):
        return "Jianshu"
    
    def get_character_limit(self):
        return 50000  # Jianshu supports long-form content
