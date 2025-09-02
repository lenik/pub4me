"""
Brunch Publisher - Korean content creation platform by Kakao
"""

from ..base import BasePublisher
import requests
import json

class BrunchPublisher(BasePublisher):
    """Publisher for Brunch (브런치) - Kakao's content platform"""
    
    def __init__(self, config):
        super().__init__(config)
        self.base_url = "https://brunch.co.kr"
        self.access_token = config.get('access_token', '')
        self.user_id = config.get('user_id', '')
        
    def publish(self, title, content, **kwargs):
        """
        Publish to Brunch
        Note: Brunch does not have a public API for content creation
        """
        try:
            # Brunch is a curated content platform without public API
            # Content creation requires web interface and approval process
            
            return self._create_error_result(
                "Brunch content creation requires web interface and approval",
                details={
                    'platform': 'brunch',
                    'reason': 'No public API, curated platform',
                    'suggestion': 'Use web interface and follow Brunch guidelines'
                }
            )
            
        except Exception as e:
            return self._create_error_result(f"Brunch publishing failed: {str(e)}")
    
    def get_platform_name(self):
        return "Brunch"
    
    def get_character_limit(self):
        return 50000  # Brunch supports long-form content
