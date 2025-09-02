"""
Velog Publisher - Korean developer blogging platform
"""

from ..base import BasePublisher
import requests
import json

class VelogPublisher(BasePublisher):
    """Publisher for Velog (벨로그) - Korean developer community"""
    
    def __init__(self, config):
        super().__init__(config)
        self.base_url = "https://velog.io"
        self.graphql_url = "https://v2.velog.io/graphql"
        self.access_token = config.get('access_token', '')
        self.username = config.get('username', '')
        
    def publish(self, title, content, **kwargs):
        """
        Publish to Velog
        Note: Velog uses GraphQL but has limited public API access
        """
        try:
            # Velog uses GraphQL API but it's not publicly documented
            # Content creation typically requires web interface
            
            return self._create_error_result(
                "Velog posting requires web interface access",
                details={
                    'platform': 'velog',
                    'reason': 'Limited public API access',
                    'suggestion': 'Use web automation for content posting'
                }
            )
            
        except Exception as e:
            return self._create_error_result(f"Velog publishing failed: {str(e)}")
    
    def get_platform_name(self):
        return "Velog"
    
    def get_character_limit(self):
        return 50000  # Velog supports long-form technical content
