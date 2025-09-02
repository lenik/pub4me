"""
Interaction Query Module: Tracks engagement metrics from various platforms
"""

import requests
import logging
from typing import Dict, Any, Optional, List
from abc import ABC, abstractmethod
from datetime import datetime

logger = logging.getLogger(__name__)

class BaseTracker(ABC):
    """Base class for platform engagement trackers"""
    
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Pub4Me/1.0 (Engagement-Tracker)'
        })
    
    @abstractmethod
    def get_engagement_metrics(self, post_url: str) -> Dict[str, Any]:
        """Get engagement metrics for a post"""
        pass

class TwitterTracker(BaseTracker):
    """Tracker for Twitter/X engagement"""
    
    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        self.bearer_token = config.get('bearer_token', '')
        if self.bearer_token:
            self.session.headers.update({
                'Authorization': f'Bearer {self.bearer_token}'
            })
    
    def get_engagement_metrics(self, post_url: str) -> Dict[str, Any]:
        """Get Twitter engagement metrics"""
        if not self.bearer_token:
            return {"error": "Missing bearer token"}
        
        # Extract tweet ID from URL
        tweet_id = self._extract_tweet_id(post_url)
        if not tweet_id:
            return {"error": "Invalid Twitter URL"}
        
        try:
            url = f'https://api.twitter.com/2/tweets/{tweet_id}'
            params = {
                'tweet.fields': 'public_metrics,created_at',
                'expansions': 'author_id'
            }
            
            response = self.session.get(url, params=params)
            response.raise_for_status()
            data = response.json()
            
            metrics = data.get('data', {}).get('public_metrics', {})
            
            return {
                "url": post_url,
                "likes": metrics.get('like_count', 0),
                "retweets": metrics.get('retweet_count', 0),
                "replies": metrics.get('reply_count', 0),
                "quotes": metrics.get('quote_count', 0),
                "impressions": metrics.get('impression_count', 0),
                "last_updated": datetime.now().isoformat()
            }
        
        except Exception as e:
            logger.error(f"Failed to get Twitter metrics: {e}")
            return {"error": str(e)}
    
    def _extract_tweet_id(self, url: str) -> Optional[str]:
        """Extract tweet ID from Twitter URL"""
        import re
        pattern = r'twitter\.com/\w+/status/(\d+)'
        match = re.search(pattern, url)
        return match.group(1) if match else None

class MediumTracker(BaseTracker):
    """Tracker for Medium engagement"""
    
    def get_engagement_metrics(self, post_url: str) -> Dict[str, Any]:
        """Get Medium engagement metrics"""
        # Medium doesn't provide public API for engagement metrics
        # This would require web scraping or Medium Partner Program access
        return {
            "url": post_url,
            "claps": 0,  # Would need scraping
            "responses": 0,  # Would need scraping
            "note": "Medium metrics require web scraping or partner access",
            "last_updated": datetime.now().isoformat()
        }

class MastodonTracker(BaseTracker):
    """Tracker for Mastodon engagement"""
    
    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        self.instance = config.get('instance', 'https://mastodon.social')
        self.access_token = config.get('access_token', '')
        if self.access_token:
            self.session.headers.update({
                'Authorization': f'Bearer {self.access_token}'
            })
    
    def get_engagement_metrics(self, post_url: str) -> Dict[str, Any]:
        """Get Mastodon engagement metrics"""
        if not self.access_token:
            return {"error": "Missing access token"}
        
        # Extract status ID from URL
        status_id = self._extract_status_id(post_url)
        if not status_id:
            return {"error": "Invalid Mastodon URL"}
        
        try:
            url = f'{self.instance}/api/v1/statuses/{status_id}'
            response = self.session.get(url)
            response.raise_for_status()
            data = response.json()
            
            return {
                "url": post_url,
                "likes": data.get('favourites_count', 0),
                "reblogs": data.get('reblogs_count', 0),
                "replies": data.get('replies_count', 0),
                "last_updated": datetime.now().isoformat()
            }
        
        except Exception as e:
            logger.error(f"Failed to get Mastodon metrics: {e}")
            return {"error": str(e)}
    
    def _extract_status_id(self, url: str) -> Optional[str]:
        """Extract status ID from Mastodon URL"""
        import re
        pattern = r'/(\d+)$'
        match = re.search(pattern, url)
        return match.group(1) if match else None

class RedditTracker(BaseTracker):
    """Tracker for Reddit engagement"""
    
    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        self.client_id = config.get('client_id', '')
        self.client_secret = config.get('client_secret', '')
        self.access_token = None
        
        if self.client_id and self.client_secret:
            self._authenticate()
    
    def _authenticate(self):
        """Authenticate with Reddit API"""
        auth = requests.auth.HTTPBasicAuth(self.client_id, self.client_secret)
        data = {'grant_type': 'client_credentials'}
        headers = {'User-Agent': 'Pub4Me/1.0'}
        
        try:
            response = requests.post('https://www.reddit.com/api/v1/access_token',
                                   auth=auth, data=data, headers=headers)
            response.raise_for_status()
            token_data = response.json()
            self.access_token = token_data['access_token']
            
            self.session.headers.update({
                'Authorization': f'Bearer {self.access_token}'
            })
        except Exception as e:
            logger.error(f"Reddit authentication failed: {e}")
    
    def get_engagement_metrics(self, post_url: str) -> Dict[str, Any]:
        """Get Reddit engagement metrics"""
        if not self.access_token:
            return {"error": "Authentication failed"}
        
        try:
            # Convert Reddit URL to API format
            api_url = post_url.replace('www.reddit.com', 'oauth.reddit.com') + '.json'
            
            response = self.session.get(api_url)
            response.raise_for_status()
            data = response.json()
            
            post_data = data[0]['data']['children'][0]['data']
            
            return {
                "url": post_url,
                "upvotes": post_data.get('ups', 0),
                "downvotes": post_data.get('downs', 0),
                "score": post_data.get('score', 0),
                "comments": post_data.get('num_comments', 0),
                "last_updated": datetime.now().isoformat()
            }
        
        except Exception as e:
            logger.error(f"Failed to get Reddit metrics: {e}")
            return {"error": str(e)}

class TrackerFactory:
    """Factory for creating platform-specific trackers"""
    
    _trackers = {
        'twitter': TwitterTracker,
        'x': TwitterTracker,
        'medium': MediumTracker,
        'mastodon': MastodonTracker,
        'reddit': RedditTracker,
    }
    
    @classmethod
    def get_tracker(cls, platform: str, config: Dict[str, Any]) -> Optional[BaseTracker]:
        """Get tracker for specific platform"""
        platform_lower = platform.lower()
        
        if platform_lower not in cls._trackers:
            logger.warning(f"No tracker available for platform: {platform}")
            return None
        
        return cls._trackers[platform_lower](config)

class EngagementTracker:
    """Manages engagement tracking across multiple platforms"""
    
    def __init__(self, config_manager, status_manager):
        self.config = config_manager
        self.status_manager = status_manager
    
    def update_engagement_metrics(self, filename: str, platform: str, post_url: str):
        """Update engagement metrics for a specific post"""
        platform_config = self.config.get_platform_config(platform)
        tracker = TrackerFactory.get_tracker(platform, platform_config)
        
        if not tracker:
            logger.warning(f"No tracker available for {platform}")
            return
        
        metrics = tracker.get_engagement_metrics(post_url)
        
        if "error" not in metrics:
            self.status_manager.update_status(filename, platform, metrics)
            logger.info(f"Updated {platform} metrics for {filename}")
        else:
            logger.error(f"Failed to update {platform} metrics: {metrics['error']}")
    
    def update_all_metrics(self, filename: str):
        """Update metrics for all platforms for a file"""
        status_data = self.status_manager.get_status(filename)
        
        for platform, platform_data in status_data.items():
            if 'url' in platform_data:
                self.update_engagement_metrics(filename, platform, platform_data['url'])
    
    def update_all_files(self):
        """Update metrics for all tracked files"""
        tracked_files = self.status_manager.list_tracked_files()
        
        for filename in tracked_files:
            logger.info(f"Updating metrics for {filename}")
            self.update_all_metrics(filename)
