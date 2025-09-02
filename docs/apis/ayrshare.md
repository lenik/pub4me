# Ayrshare API Documentation

## Overview
Ayrshare is a comprehensive social media API that enables developers to post, schedule, and manage content across multiple social platforms. It serves as a unified interface for social media automation and analytics.

## Authentication
- **API Key**: Bearer token authentication
- **JWT Tokens**: For enhanced security
- **Rate Limiting**: Generous limits with upgrade options
- **Webhook Support**: Real-time notifications

## Base URL
```
https://app.ayrshare.com/api
```

## Authentication Setup

### 1. Get API Key
1. Sign up at https://www.ayrshare.com/
2. Go to your dashboard
3. Generate API key
4. Use in Authorization header

### 2. Authentication Header
```
Authorization: Bearer {your_api_key}
Content-Type: application/json
```

## Supported Platforms
- **Twitter/X**: Posts, threads, media
- **Facebook**: Pages, groups, personal profiles
- **Instagram**: Business accounts, stories
- **LinkedIn**: Personal, company pages
- **YouTube**: Video uploads, community posts
- **TikTok**: Video posts
- **Pinterest**: Pins, boards
- **Reddit**: Subreddit posts
- **Telegram**: Channel posts
- **WhatsApp Business**: Messages

## Core Operations

### 1. Create Post
**Endpoint**: `POST /post`

**Request Body**:
```json
{
  "post": "Amazing content with #hashtags and @mentions! 🚀",
  "platforms": ["twitter", "facebook", "linkedin"],
  "mediaUrls": [
    "https://example.com/image1.jpg",
    "https://example.com/image2.jpg"
  ],
  "scheduleDate": "2024-01-01T12:00:00.000Z",
  "profileKeys": ["profile1", "profile2"],
  "shortenLinks": true,
  "facebookOptions": {
    "pageId": "your_page_id"
  },
  "instagramOptions": {
    "storyMode": false
  },
  "twitterOptions": {
    "thread": false
  }
}
```

**Platform-Specific Options**:
```json
{
  "facebookOptions": {
    "pageId": "page_id",
    "groupId": "group_id"
  },
  "instagramOptions": {
    "storyMode": true,
    "location": "New York, NY"
  },
  "linkedInOptions": {
    "companyId": "company_id"
  },
  "twitterOptions": {
    "thread": true,
    "replyToId": "tweet_id"
  },
  "youtubeOptions": {
    "title": "Video Title",
    "description": "Video description",
    "tags": ["tag1", "tag2"],
    "categoryId": "22",
    "privacy": "public"
  }
}
```

**Response**:
```json
{
  "status": "success",
  "id": "post_id_here",
  "postIds": {
    "twitter": "1234567890",
    "facebook": "page_id_post_id",
    "linkedin": "urn:li:share:1234567890"
  },
  "errors": [],
  "refId": "reference_id"
}
```

### 2. Schedule Post
**Endpoint**: `POST /post`

**Request Body**:
```json
{
  "post": "Scheduled content for later!",
  "platforms": ["twitter", "linkedin"],
  "scheduleDate": "2024-01-01T15:30:00.000Z",
  "timeZone": "America/New_York"
}
```

### 3. Get Post Status
**Endpoint**: `GET /post/{postId}`

**Response**:
```json
{
  "id": "post_id_here",
  "post": "Post content",
  "platforms": ["twitter", "facebook"],
  "status": "published",
  "scheduleDate": "2024-01-01T12:00:00.000Z",
  "publishedDate": "2024-01-01T12:00:15.000Z",
  "postIds": {
    "twitter": "1234567890",
    "facebook": "page_id_post_id"
  },
  "analytics": {
    "twitter": {
      "likes": 42,
      "retweets": 15,
      "replies": 8
    }
  }
}
```

### 4. Delete Post
**Endpoint**: `DELETE /delete/{postId}`

**Response**:
```json
{
  "status": "success",
  "message": "Post deleted successfully",
  "deletedFrom": ["twitter", "facebook", "linkedin"],
  "errors": {
    "instagram": "Instagram does not support post deletion via API"
  }
}
```

**Note**: Instagram and TikTok don't support post deletion via API.

### 5. Update Post
**Endpoint**: `PUT /post/{postId}`

**Request Body**:
```json
{
  "post": "Updated post content",
  "scheduleDate": "2024-01-01T16:00:00.000Z"
}
```

**Note**: Only scheduled posts can be updated.

## Media Upload

### 1. Upload Media
**Endpoint**: `POST /upload`

**Request Body** (multipart/form-data):
```
file: [binary_file_data]
fileName: "image.jpg"
```

**Response**:
```json
{
  "status": "success",
  "url": "https://ayrshare-media.s3.amazonaws.com/uploads/image.jpg"
}
```

### 2. Media Requirements
- **Images**: JPEG, PNG, GIF, WebP
- **Videos**: MP4, MOV, AVI (platform-dependent)
- **File Size**: Up to 100MB per file
- **Multiple Files**: Up to 10 files per post

## Analytics

### 1. Get Post Analytics
**Endpoint**: `GET /analytics/post/{postId}`

**Response**:
```json
{
  "id": "post_id_here",
  "analytics": {
    "twitter": {
      "impressions": 1500,
      "likes": 42,
      "retweets": 15,
      "replies": 8,
      "clicks": 25
    },
    "facebook": {
      "reach": 800,
      "likes": 30,
      "comments": 5,
      "shares": 12,
      "clicks": 18
    },
    "linkedin": {
      "impressions": 600,
      "likes": 20,
      "comments": 3,
      "shares": 8,
      "clicks": 15
    }
  }
}
```

### 2. Get Profile Analytics
**Endpoint**: `GET /analytics/profile`

**Parameters**:
- `platforms`: Comma-separated platform list
- `startDate`: Start date (YYYY-MM-DD)
- `endDate`: End date (YYYY-MM-DD)

### 3. Get Historical Analytics
**Endpoint**: `GET /analytics/history`

**Parameters**:
- `platforms`: Platform filter
- `days`: Number of days (7, 30, 90)
- `metrics`: Specific metrics to retrieve

## Profile Management

### 1. Get Profiles
**Endpoint**: `GET /profiles`

**Response**:
```json
{
  "profiles": [
    {
      "profileKey": "twitter_profile",
      "platform": "twitter",
      "username": "@username",
      "displayName": "Display Name",
      "verified": true,
      "followers": 10000
    },
    {
      "profileKey": "facebook_page",
      "platform": "facebook",
      "pageName": "Business Page",
      "pageId": "page_id_here",
      "followers": 5000
    }
  ]
}
```

### 2. Add Profile
**Endpoint**: `POST /profiles/add`

**Request Body**:
```json
{
  "platform": "twitter",
  "authToken": "oauth_token",
  "authSecret": "oauth_secret"
}
```

### 3. Remove Profile
**Endpoint**: `DELETE /profiles/{profileKey}`

## Comments Management

### 1. Get Comments
**Endpoint**: `GET /comments/{postId}`

**Response**:
```json
{
  "comments": [
    {
      "id": "comment_id",
      "platform": "twitter",
      "author": "username",
      "text": "Great post!",
      "createdAt": "2024-01-01T12:30:00.000Z",
      "likes": 5
    }
  ]
}
```

### 2. Reply to Comment
**Endpoint**: `POST /comments/reply`

**Request Body**:
```json
{
  "commentId": "comment_id",
  "platform": "twitter",
  "reply": "Thanks for your feedback!"
}
```

### 3. Delete Comment
**Endpoint**: `DELETE /comments/{commentId}`

## Webhooks

### 1. Configure Webhook
**Endpoint**: `POST /webhooks`

**Request Body**:
```json
{
  "url": "https://yoursite.com/webhook",
  "events": ["post.published", "post.failed", "analytics.updated"]
}
```

### 2. Webhook Events
- `post.published`: Post successfully published
- `post.failed`: Post failed to publish
- `post.scheduled`: Post scheduled successfully
- `analytics.updated`: New analytics data available
- `comment.received`: New comment on post

### 3. Webhook Payload
```json
{
  "event": "post.published",
  "postId": "post_id_here",
  "platforms": ["twitter", "facebook"],
  "timestamp": "2024-01-01T12:00:00.000Z",
  "data": {
    "postIds": {
      "twitter": "1234567890",
      "facebook": "page_id_post_id"
    }
  }
}
```

## Rate Limits
- **Free Plan**: 10 posts per month
- **Starter Plan**: 100 posts per month
- **Growth Plan**: 1,000 posts per month
- **Business Plan**: 10,000 posts per month
- **Enterprise**: Custom limits

## Error Handling
**Error Response Format**:
```json
{
  "status": "error",
  "message": "Invalid API key",
  "code": "INVALID_API_KEY",
  "errors": [
    {
      "platform": "twitter",
      "error": "Authentication failed"
    }
  ]
}
```

**Common Error Codes**:
- `INVALID_API_KEY`: Invalid or missing API key
- `RATE_LIMIT_EXCEEDED`: Too many requests
- `INVALID_PLATFORM`: Unsupported platform
- `MEDIA_TOO_LARGE`: File size exceeds limit
- `POST_NOT_FOUND`: Post ID doesn't exist

## Best Practices
1. **Content Optimization**: Customize content for each platform
2. **Media Quality**: Use high-resolution images and videos
3. **Scheduling**: Post at optimal times for each platform
4. **Analytics**: Monitor performance and adjust strategy
5. **Error Handling**: Implement retry logic for failed posts
6. **Rate Limits**: Respect API limits and upgrade as needed
7. **Webhooks**: Use webhooks for real-time updates
8. **Testing**: Test with small audiences before scaling

## Platform-Specific Features

### Twitter/X
- Thread support
- Reply to tweets
- Quote tweets
- Polls
- Spaces integration

### Facebook
- Page and group posting
- Story posting
- Event creation
- Live video scheduling

### Instagram
- Story posting
- IGTV uploads
- Reels support
- Shopping tags

### LinkedIn
- Company page posting
- Article publishing
- Event creation
- Newsletter support

### YouTube
- Video uploads
- Community posts
- Shorts support
- Live streaming

## SDKs and Libraries
- **Node.js**: @ayrshare/ayrshare-node
- **Python**: ayrshare-python
- **PHP**: ayrshare-php
- **Ruby**: ayrshare-ruby
- **Java**: ayrshare-java
- **C#**: Ayrshare.NET

## Example Implementation
```python
import requests

class AyrshareAPI:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://app.ayrshare.com/api"
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
    
    def create_post(self, content, platforms, media_urls=None, schedule_date=None):
        payload = {
            "post": content,
            "platforms": platforms
        }
        
        if media_urls:
            payload["mediaUrls"] = media_urls
        
        if schedule_date:
            payload["scheduleDate"] = schedule_date
        
        response = requests.post(
            f"{self.base_url}/post",
            headers=self.headers,
            json=payload
        )
        
        return response.json()
    
    def get_analytics(self, post_id):
        response = requests.get(
            f"{self.base_url}/analytics/post/{post_id}",
            headers=self.headers
        )
        
        return response.json()
    
    def delete_post(self, post_id):
        response = requests.delete(
            f"{self.base_url}/delete/{post_id}",
            headers=self.headers
        )
        
        return response.json()
```

## Useful Resources
- API Documentation: https://www.ayrshare.com/docs/
- Dashboard: https://app.ayrshare.com/
- GitHub Repository: https://github.com/ayrshare/social-media-api
- Support: https://www.ayrshare.com/support/
- Pricing: https://www.ayrshare.com/pricing/
