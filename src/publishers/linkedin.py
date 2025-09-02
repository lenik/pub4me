"""
LinkedIn publisher
"""

from typing import Dict, Any
from .base import BasePublisher, PublishResult

class LinkedInPublisher(BasePublisher):
    """Publisher for LinkedIn"""
    
    @property
    def platform_name(self) -> str:
        return "linkedin"
    
    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        self.access_token = config.get('access_token', '')
        if self.access_token:
            self.session.headers.update({
                'Authorization': f'Bearer {self.access_token}',
                'Content-Type': 'application/json'
            })
    
    def publish(self, content: str, metadata: Dict[str, Any]) -> PublishResult:
        """Publish LinkedIn post"""
        if not self.access_token:
            return self._create_error_result('Missing access token')
        
        # Get user profile first
        try:
            profile_response = self._make_request('GET', 'https://api.linkedin.com/v2/people/~')
            profile_data = profile_response.json()
            person_urn = profile_data['id']
            
            # Create post
            url = 'https://api.linkedin.com/v2/ugcPosts'
            data = {
                "author": f"urn:li:person:{person_urn}",
                "lifecycleState": "PUBLISHED",
                "specificContent": {
                    "com.linkedin.ugc.ShareContent": {
                        "shareCommentary": {
                            "text": content
                        },
                        "shareMediaCategory": "NONE"
                    }
                },
                "visibility": {
                    "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
                }
            }
            
            response = self._make_request('POST', url, json=data)
            result_data = response.json()
            
            post_id = result_data.get('id', '').split(':')[-1]
            post_url = f"https://www.linkedin.com/feed/update/{post_id}" if post_id else None
            
            return self._create_success_result(post_url, result_data)
        
        except Exception as e:
            return self._create_error_result(str(e))
