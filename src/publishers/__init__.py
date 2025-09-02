"""
Publisher plugins for various platforms
"""

from .base import BasePublisher, PublishResult
from .twitter import TwitterPublisher
from .medium import MediumPublisher
from .mastodon import MastodonPublisher
from .reddit import RedditPublisher
from .linkedin import LinkedInPublisher
from .facebook import FacebookPublisher
from .instagram import InstagramPublisher
from .pinterest import PinterestPublisher
from .tiktok import TikTokPublisher
from .youtube import YouTubePublisher
from .telegram import TelegramPublisher
from .wordpress import WordPressPublisher
from .substack import SubstackPublisher
from .squarespace import SquarespacePublisher
from .wix import WixPublisher
from .blogger import BloggerPublisher
from .hubpages import HubPagesPublisher
from .buffer import BufferPublisher
from .ayrshare import AyrsharePublisher
from .hootsuite import HootsuitePublisher

# Regional Publishers
from .ja import *
from .ko import *
from .zh import *
from .ru import *

__all__ = [
    'BasePublisher',
    'PublishResult',
    'TwitterPublisher',
    'MediumPublisher',
    'MastodonPublisher',
    'RedditPublisher',
    'LinkedInPublisher',
    'FacebookPublisher',
    'InstagramPublisher',
    'PinterestPublisher',
    'TikTokPublisher',
    'YouTubePublisher',
    'TelegramPublisher',
    'WordPressPublisher',
    'SubstackPublisher',
    'SquarespacePublisher',
    'WixPublisher',
    'BloggerPublisher',
    'HubPagesPublisher',
    'BufferPublisher',
    'AyrsharePublisher',
    'HootsuitePublisher',
    # Japanese Publishers
    'FiveChPublisher',
    'NiconicoPublisher',
    'PixivPublisher',
    'MixiPublisher',
    'AmebaPublisher',
    'HatenaPublisher',
    'NotePublisher',
    # Korean Publishers
    'TheQooPublisher',
    'DCinsidePublisher',
    'NaverPublisher',
    'DaumPublisher',
    'TistoryPublisher',
    'VelogPublisher',
    'BrunchPublisher',
    # Chinese Publishers
    'ZhihuPublisher',
    'WeiboPublisher',
    'WeChatPublisher',
    'DoubanPublisher',
    'BilibiliPublisher',
    'XiaohongshuPublisher',
    'JianshuPublisher',
    'CSDNPublisher',
    # Russian Publishers
    'VKPublisher',
    'OdnoklassnikiPublisher',
    'YandexPublisher',
    'HabrPublisher',
    'PikabuPublisher',
]
