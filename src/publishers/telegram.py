"""
Telegram publisher
"""

from typing import Dict, Any
from .base import BasePublisher, PublishResult

class TelegramPublisher(BasePublisher):
    """Publisher for Telegram"""
    
    @property
    def platform_name(self) -> str:
        return "telegram"
    
    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        self.bot_token = config.get('bot_token', '')
        self.chat_id = config.get('chat_id', '')
    
    def publish(self, content: str, metadata: Dict[str, Any]) -> PublishResult:
        """Publish Telegram message"""
        if not self.bot_token or not self.chat_id:
            return self._create_error_result('Missing bot token or chat ID')
        
        url = f'https://api.telegram.org/bot{self.bot_token}/sendMessage'
        data = {
            'chat_id': self.chat_id,
            'text': content,
            'parse_mode': 'Markdown'
        }
        
        try:
            response = self._make_request('POST', url, json=data)
            result_data = response.json()
            
            if result_data.get('ok'):
                message_id = result_data.get('result', {}).get('message_id')
                message_url = f"https://t.me/c/{self.chat_id}/{message_id}" if message_id else None
                return self._create_success_result(message_url, result_data)
            else:
                return self._create_error_result(result_data.get('description', 'Unknown error'))
        
        except Exception as e:
            return self._create_error_result(str(e))
