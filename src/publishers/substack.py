"""
Substack publisher
"""

from typing import Dict, Any
from .base import BasePublisher, PublishResult

class SubstackPublisher(BasePublisher):
    """Publisher for Substack"""
    
    @property
    def platform_name(self) -> str:
        return "substack"
    
    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        self.api_key = config.get('api_key', '')
        self.publication_id = config.get('publication_id', '')
    
    def publish(self, content: str, metadata: Dict[str, Any]) -> PublishResult:
        """Publish Substack post"""
        if not self.api_key or not self.publication_id:
            return self._create_error_result('Missing API key or publication ID')
        
        # Substack API is limited - this is a placeholder implementation
        return self._create_error_result('Substack API access is limited - consider using web automation')
