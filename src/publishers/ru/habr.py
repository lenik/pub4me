"""
Habr Publisher - Russian IT community and blogging platform
"""

from ..base import BasePublisher
import requests
import json

class HabrPublisher(BasePublisher):
    """Publisher for Habr (Хабр) - Russian IT community"""
    
    def __init__(self, config):
        super().__init__(config)
        self.base_url = "https://habr.com"
        self.api_url = "https://habr.com/api/v2"
        self.access_token = config.get('access_token', '')
        self.username = config.get('username', '')
        
    def publish(self, title, content, **kwargs):
        """
        Publish to Habr
        Note: Habr does not have a public API for content creation
        """
        try:
            # Habr doesn't provide public API for article publishing
            # Content creation requires web interface and moderation
            
            return self._create_error_result(
                "Habr article publishing requires web interface and moderation",
                details={
                    'platform': 'habr',
                    'reason': 'No public API, requires moderation',
                    'suggestion': 'Use web interface and follow Habr guidelines'
                }
            )
            
        except Exception as e:
            return self._create_error_result(f"Habr publishing failed: {str(e)}")
    
    def get_platform_name(self):
        return "Habr"
    
    def get_character_limit(self):
        return 50000  # Habr supports long-form technical content
