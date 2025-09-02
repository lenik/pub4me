"""
Base publisher class and common utilities
"""

import requests
import logging
from typing import Dict, Any, Optional
from abc import ABC, abstractmethod
from dataclasses import dataclass

logger = logging.getLogger(__name__)

@dataclass
class PublishResult:
    """Result of a publishing attempt"""
    success: bool
    platform: str
    url: Optional[str] = None
    error: Optional[str] = None
    response_data: Optional[Dict[str, Any]] = None

class BasePublisher(ABC):
    """Base class for platform publishers"""
    
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Pub4Me/1.0 (Auto-Publisher)'
        })
    
    @abstractmethod
    def publish(self, content: str, metadata: Dict[str, Any]) -> PublishResult:
        """Publish content to platform"""
        pass
    
    @property
    @abstractmethod
    def platform_name(self) -> str:
        """Return the platform name"""
        pass
    
    def _make_request(self, method: str, url: str, **kwargs) -> requests.Response:
        """Make HTTP request with error handling"""
        try:
            response = self.session.request(method, url, **kwargs)
            response.raise_for_status()
            return response
        except requests.exceptions.RequestException as e:
            logger.error(f"Request failed: {e}")
            raise
    
    def _create_success_result(self, url: str, response_data: Optional[Dict[str, Any]] = None) -> PublishResult:
        """Create a successful publish result"""
        return PublishResult(
            success=True,
            platform=self.platform_name,
            url=url,
            response_data=response_data
        )
    
    def _create_error_result(self, error: str) -> PublishResult:
        """Create an error publish result"""
        return PublishResult(
            success=False,
            platform=self.platform_name,
            error=error
        )
