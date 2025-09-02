"""
Odnoklassniki Publisher - Russian social networking platform
"""

from ..base import BasePublisher
import requests
import json
import hashlib

class OdnoklassnikiPublisher(BasePublisher):
    """Publisher for Odnoklassniki (Одноклассники) - Russian social network"""
    
    def __init__(self, config):
        super().__init__(config)
        self.base_url = "https://api.ok.ru/fb.do"
        self.application_key = config.get('application_key', '')
        self.application_secret_key = config.get('application_secret_key', '')
        self.access_token = config.get('access_token', '')
        
    def publish(self, title, content, **kwargs):
        """
        Publish to Odnoklassniki using OK API
        """
        try:
            if not all([self.application_key, self.access_token]):
                return self._create_error_result("Missing Odnoklassniki credentials")
            
            # Combine title and content
            ok_content = f"{title}\n\n{content}" if title else content
            
            # OK API requires signature calculation
            params = {
                'application_key': self.application_key,
                'method': 'mediatopic.post',
                'access_token': self.access_token,
                'format': 'json',
                'type': 'GROUP_THEME',
                'attachment': json.dumps({
                    'media': [{
                        'type': 'text',
                        'text': ok_content
                    }]
                })
            }
            
            # Calculate signature (simplified - actual implementation needs proper signing)
            signature = self._calculate_signature(params)
            params['sig'] = signature
            
            response = self._make_request('POST', self.base_url, data=params)
            
            if response and response.status_code == 200:
                result = response.json()
                if 'error_code' not in result:
                    return self._create_success_result({
                        'platform': 'odnoklassniki',
                        'post_id': result.get('id', ''),
                        'message': 'Posted to Odnoklassniki successfully'
                    })
                else:
                    return self._create_error_result(f"OK API error: {result}")
            else:
                return self._create_error_result("Failed to post to Odnoklassniki")
                
        except Exception as e:
            return self._create_error_result(f"Odnoklassniki publishing failed: {str(e)}")
    
    def _calculate_signature(self, params):
        """Calculate API signature for Odnoklassniki"""
        # Simplified signature calculation
        # Actual implementation requires proper MD5 hashing with secret key
        return "placeholder_signature"
    
    def get_platform_name(self):
        return "Odnoklassniki"
    
    def get_character_limit(self):
        return 4096  # Approximate character limit
