# TikTok API Documentation

## Overview
TikTok provides several APIs for developers, including the Content Posting API, Display API, and Research API. The platform focuses on short-form video content and has specific requirements for API access.

## Important Notice
TikTok APIs require approval and are primarily available to verified developers and businesses. Personal use is limited, and most APIs require business partnerships or specific use cases.

## Available APIs

### 1. TikTok Content Posting API
- **Purpose**: Post videos and photos to TikTok
- **Requirements**: Business verification, app approval
- **Features**: Upload videos, photos, check status

### 2. TikTok Display API
- **Purpose**: Display TikTok content on external platforms
- **Features**: Embed videos, user profiles, hashtag feeds
- **Use Cases**: Website integration, content curation

### 3. TikTok Research API
- **Purpose**: Academic and research access to public data
- **Requirements**: Academic institution affiliation
- **Features**: Public video metadata, user statistics

## Authentication
- **OAuth 2.0**: Required for user-based operations
- **Client Credentials**: For app-only access
- **Access Tokens**: Short-lived tokens requiring refresh
- **App Review**: Mandatory for production use

## Base URLs
```
Content Posting API: https://open.tiktokapis.com/v2/
Display API: https://open-api.tiktok.com/
Research API: https://open.tiktokapis.com/v2/research/
```

## Content Posting API Setup

### 1. Prerequisites
1. TikTok for Developers account
2. Business verification
3. App creation and approval
4. Content Posting API access granted

### 2. OAuth 2.0 Flow
**Authorization URL**:
```
https://www.tiktok.com/v2/auth/authorize/?client_key={client_key}&scope={scopes}&response_type=code&redirect_uri={redirect_uri}
```

**Token Exchange**:
```
POST https://open.tiktokapis.com/v2/oauth/token/
Content-Type: application/x-www-form-urlencoded

client_key={client_key}&client_secret={client_secret}&code={code}&grant_type=authorization_code&redirect_uri={redirect_uri}
```

## Required Scopes
- `video.upload`: Upload videos
- `video.publish`: Publish videos
- `user.info.basic`: Basic user information

## Content Posting Operations

### 1. Initialize Video Upload
**Endpoint**: `POST /post/publish/video/init/`

**Headers**:
```
Authorization: Bearer {access_token}
Content-Type: application/json; charset=UTF-8
```

**Request Body**:
```json
{
  "post_info": {
    "title": "Amazing video content! #fyp #viral",
    "privacy_level": "SELF_ONLY",
    "disable_duet": false,
    "disable_comment": false,
    "disable_stitch": false,
    "video_cover_timestamp_ms": 1000
  },
  "source_info": {
    "source": "FILE_UPLOAD",
    "video_size": 10485760,
    "chunk_size": 10485760,
    "total_chunk_count": 1
  }
}
```

**Privacy Levels**:
- `SELF_ONLY`: Private (only you can see)
- `MUTUAL_FOLLOW_FRIENDS`: Friends only
- `FOLLOWER_OF_CREATOR`: Followers only
- `PUBLIC_TO_EVERYONE`: Public

**Response**:
```json
{
  "data": {
    "publish_id": "publish_id_here",
    "upload_url": "https://upload.tiktokapis.com/..."
  },
  "error": {
    "code": "ok",
    "message": "",
    "log_id": "log_id_here"
  }
}
```

### 2. Upload Video File
**Endpoint**: Use upload_url from initialization

**Method**: `PUT`

**Headers**:
```
Content-Range: bytes 0-{file_size-1}/{file_size}
Content-Length: {file_size}
Content-Type: video/mp4
```

**Body**: Binary video data

### 3. Publish Video
**Endpoint**: `POST /post/publish/status/fetch/`

**Request Body**:
```json
{
  "publish_id": "publish_id_from_init"
}
```

**Response**:
```json
{
  "data": {
    "status": "PROCESSING_DOWNLOAD",
    "fail_reason": "",
    "publicaly_available_post_id": [
      "video_id_here"
    ]
  }
}
```

**Status Values**:
- `PROCESSING_DOWNLOAD`: Video being processed
- `PROCESSING_UPLOAD`: Upload in progress
- `PUBLISHED`: Successfully published
- `FAILED`: Upload/publish failed

### 4. Photo Posting
**Endpoint**: `POST /post/publish/content/init/`

**Request Body**:
```json
{
  "post_info": {
    "title": "Beautiful photo! #photography",
    "privacy_level": "PUBLIC_TO_EVERYONE",
    "disable_comment": false,
    "auto_add_music": true
  },
  "source_info": {
    "source": "PULL_FROM_URL",
    "photo_cover_index": 1,
    "photo_images": [
      "https://example.com/photo1.jpg",
      "https://example.com/photo2.jpg"
    ]
  }
}
```

## Display API

### 1. Get User Info
**Endpoint**: `GET /user/info/`

**Parameters**:
- `fields`: user.display_name,user.bio_description,user.avatar_url,user.is_verified,user.follower_count,user.following_count,user.likes_count,user.video_count

### 2. Get User Videos
**Endpoint**: `GET /video/list/`

**Parameters**:
- `fields`: video.id,video.create_time,video.cover_image_url,video.share_url,video.video_description,video.duration,video.height,video.width,video.title,video.embed_html,video.embed_link,video.like_count,video.comment_count,video.share_count,video.view_count

### 3. Get Video Details
**Endpoint**: `GET /video/query/`

**Parameters**:
- `video_ids`: Comma-separated video IDs
- `fields`: Same as user videos

## Video Requirements

### Technical Specifications
- **Format**: MP4, WebM, MOV
- **Duration**: 15 seconds to 10 minutes
- **File Size**: Max 287MB
- **Resolution**: Min 540x960px, max 1080x1920px
- **Aspect Ratio**: 9:16 (vertical) recommended
- **Frame Rate**: 23-60 FPS
- **Bitrate**: Max 516 Kbps

### Content Guidelines
- Original content preferred
- No copyrighted music without permission
- Follow TikTok Community Guidelines
- Age-appropriate content
- No spam or misleading information
- Authentic and engaging content

## Rate Limits
- **Video Upload**: 10 videos per day per user
- **API Calls**: Varies by endpoint and app type
- **Quota Management**: Based on app approval level
- **Burst Limits**: Short-term rate limiting

## Error Handling
**Error Response Format**:
```json
{
  "data": {},
  "error": {
    "code": "access_token_invalid",
    "message": "The access token is invalid",
    "log_id": "log_id_here"
  }
}
```

**Common Error Codes**:
- `access_token_invalid`: Invalid or expired token
- `scope_not_authorized`: Insufficient permissions
- `rate_limit_exceeded`: Too many requests
- `video_too_large`: File size exceeds limit
- `invalid_video_format`: Unsupported format

## Webhooks
TikTok supports webhooks for:
- Video processing status
- Content moderation results
- Account status changes

**Configuration**:
1. Set webhook URL in developer dashboard
2. Verify endpoint with challenge
3. Handle webhook events securely

## Best Practices
1. **Content Quality**: High-resolution, engaging videos
2. **Timing**: Post when your audience is most active
3. **Hashtags**: Use trending and relevant hashtags
4. **Captions**: Write compelling descriptions
5. **Consistency**: Regular posting schedule
6. **Engagement**: Respond to comments quickly
7. **Trends**: Participate in trending challenges
8. **Analytics**: Monitor performance metrics

## Content Strategy
- **Hook**: Capture attention in first 3 seconds
- **Storytelling**: Clear beginning, middle, end
- **Music**: Use trending sounds and music
- **Effects**: Leverage TikTok's built-in effects
- **Calls-to-Action**: Encourage likes, shares, follows
- **Authenticity**: Be genuine and relatable

## Analytics and Insights
Available through TikTok Analytics:
- Video views and engagement
- Audience demographics
- Peak activity times
- Content performance trends
- Follower growth metrics

## Limitations
- **Personal Accounts**: Limited API access
- **Content Restrictions**: Subject to community guidelines
- **Geographic**: API availability varies by region
- **Approval Process**: Lengthy review for API access
- **Rate Limits**: Strict limits on uploads and calls

## Alternative Solutions
For users without API access:
- **TikTok Creator Fund**: Monetization program
- **TikTok Business**: Advertising platform
- **Third-Party Tools**: Later, Buffer, Hootsuite
- **TikTok Studio**: Web-based creator tools

## SDKs and Libraries
- **JavaScript**: Official TikTok SDK
- **Python**: Unofficial community libraries
- **PHP**: Community-maintained packages
- **Java**: Third-party implementations
- **React Native**: Mobile app integration

## Compliance and Privacy
- **COPPA**: Children's privacy protection
- **GDPR**: European data protection
- **Data Usage**: Transparent data handling
- **Content Moderation**: Automated and human review
- **Safety**: User safety and well-being focus

## Useful Resources
- TikTok for Developers: https://developers.tiktok.com/
- Community Guidelines: https://www.tiktok.com/community-guidelines/
- Creator Portal: https://www.tiktok.com/creators/
- Business Help Center: https://ads.tiktok.com/help/
- Safety Center: https://www.tiktok.com/safety/
