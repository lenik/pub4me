"""
Buffer publisher (third-party service)
"""

from typing import Dict, Any
from .base import BasePublisher, PublishResult

class BufferPublisher(BasePublisher):
    """Publisher for Buffer (third-party multi-platform service)"""
    
    @property
    def platform_name(self) -> str:
        return "buffer"
    
    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        self.access_token = config.get('access_token', '')
    
    def publish(self, content: str, metadata: Dict[str, Any]) -> PublishResult:
        """Publish via Buffer"""
        if not self.access_token:
            return self._create_error_result('Missing access token')
        
        # Get profiles first
        try:
            profiles_url = f'https://api.bufferapp.com/1/profiles.json?access_token={self.access_token}'
            profiles_response = self._make_request('GET', profiles_url)
            profiles_data = profiles_response.json()
            
            if not profiles_data:
                return self._create_error_result('No Buffer profiles found')
            
            # Use first profile for simplicity
            profile_id = profiles_data[0]['id']
            
            # Create update
            url = f'https://api.bufferapp.com/1/updates/create.json'
            data = {
                'text': content,
                'profile_ids[]': profile_id,
                'access_token': self.access_token
            }
            
            response = self._make_request('POST', url, data=data)
            result_data = response.json()
            
            if result_data.get('success'):
                return self._create_success_result('Buffer scheduled', result_data)
            else:
                return self._create_error_result(result_data.get('message', 'Unknown error'))
        
        except Exception as e:
            return self._create_error_result(str(e))
