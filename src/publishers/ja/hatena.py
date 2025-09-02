"""
Hatena Publisher - Japanese blogging and bookmark service
"""

from ..base import BasePublisher
import requests
import json
import base64

class HatenaPublisher(BasePublisher):
    """Publisher for Hatena Blog (はてなブログ)"""
    
    def __init__(self, config):
        super().__init__(config)
        self.base_url = "https://blog.hatena.ne.jp"
        self.api_url = f"https://blog.hatena.ne.jp/{config.get('hatena_id', '')}/{config.get('blog_id', '')}/atom"
        self.hatena_id = config.get('hatena_id', '')
        self.api_key = config.get('api_key', '')
        self.blog_id = config.get('blog_id', '')
        
    def publish(self, title, content, **kwargs):
        """
        Publish to Hatena Blog using AtomPub API
        """
        try:
            if not all([self.hatena_id, self.api_key, self.blog_id]):
                return self._create_error_result("Missing Hatena credentials")
            
            # Hatena Blog uses AtomPub API
            entry_xml = f"""<?xml version="1.0" encoding="utf-8"?>
<entry xmlns="http://www.w3.org/2005/Atom"
       xmlns:app="http://www.w3.org/2007/app">
  <title>{title}</title>
  <author><name>{self.hatena_id}</name></author>
  <content type="text/plain">{content}</content>
  <app:control>
    <app:draft>no</app:draft>
  </app:control>
</entry>"""
            
            # Basic authentication
            auth_string = f"{self.hatena_id}:{self.api_key}"
            auth_bytes = base64.b64encode(auth_string.encode()).decode()
            
            headers = {
                'Authorization': f'Basic {auth_bytes}',
                'Content-Type': 'application/atom+xml; charset=utf-8'
            }
            
            response = self._make_request('POST', f"{self.api_url}/entry", 
                                        headers=headers, data=entry_xml)
            
            if response and response.status_code == 201:
                return self._create_success_result({
                    'platform': 'hatena',
                    'post_id': response.headers.get('Location', ''),
                    'message': 'Posted to Hatena Blog successfully'
                })
            else:
                return self._create_error_result("Failed to post to Hatena Blog")
                
        except Exception as e:
            return self._create_error_result(f"Hatena publishing failed: {str(e)}")
    
    def get_platform_name(self):
        return "Hatena"
    
    def get_character_limit(self):
        return 50000  # Hatena Blog has generous limits
