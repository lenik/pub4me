# Instagram API Documentation

## Overview
Instagram provides several APIs for different use cases. As of December 2024, the Basic Display API has been discontinued. The primary APIs are now Instagram Graph API (for business accounts) and Instagram Content Publishing API.

## Important Notice
**Instagram Basic Display API was discontinued on December 4, 2024.** Personal Instagram accounts can no longer be used for automated posting or content retrieval through official APIs.

## Available APIs

### 1. Instagram Graph API
- **Purpose**: Business and Creator accounts
- **Features**: Read posts, insights, user info
- **Limitations**: Read-only, no posting capability

### 2. Instagram Content Publishing API
- **Purpose**: Publishing content to Instagram Business accounts
- **Features**: Post photos, videos, carousels, stories
- **Requirements**: Facebook Page connected to Instagram Business account

### 3. Instagram Messaging API
- **Purpose**: Customer service and messaging
- **Features**: Send/receive messages, manage conversations
- **Requirements**: Business account with messaging enabled

## Authentication
- **Facebook App**: Required for all Instagram APIs
- **Page Access Token**: Needed for business account operations
- **Instagram Business Account**: Must be connected to Facebook Page
- **App Review**: Required for production use

## Base URLs
```
Graph API: https://graph.facebook.com/v19.0/
Content Publishing: https://graph.facebook.com/v19.0/{ig_user_id}/media
```

## Setup Requirements

### 1. Prerequisites
1. Facebook Developer Account
2. Facebook App with Instagram Basic Display or Instagram API products
3. Instagram Business or Creator Account
4. Facebook Page connected to Instagram account
5. Page Access Token with appropriate permissions

### 2. Required Permissions
- `instagram_basic`: Basic Instagram access
- `instagram_content_publish`: Publishing content
- `pages_read_engagement`: Read page insights
- `pages_show_list`: Access page information

## Content Publishing API

### 1. Create Media Container (Photo)
**Endpoint**: `POST /{ig_user_id}/media`

**Headers**:
```
Authorization: Bearer {page_access_token}
Content-Type: application/json
```

**Request Body**:
```json
{
  "image_url": "https://example.com/photo.jpg",
  "caption": "Beautiful sunset! #nature #photography",
  "access_token": "page_access_token"
}
```

**Response**:
```json
{
  "id": "container_id_here"
}
```

### 2. Publish Media Container
**Endpoint**: `POST /{ig_user_id}/media_publish`

**Request Body**:
```json
{
  "creation_id": "container_id_here",
  "access_token": "page_access_token"
}
```

**Response**:
```json
{
  "id": "published_media_id_here"
}
```

### 3. Create Video Container
**Endpoint**: `POST /{ig_user_id}/media`

**Request Body**:
```json
{
  "media_type": "VIDEO",
  "video_url": "https://example.com/video.mp4",
  "caption": "Check out this amazing video! #video",
  "access_token": "page_access_token"
}
```

### 4. Create Carousel Container
**Endpoint**: `POST /{ig_user_id}/media`

**Request Body**:
```json
{
  "media_type": "CAROUSEL",
  "children": ["child_container_id_1", "child_container_id_2"],
  "caption": "Swipe to see more! #carousel",
  "access_token": "page_access_token"
}
```

### 5. Create Story
**Endpoint**: `POST /{ig_user_id}/media`

**Request Body**:
```json
{
  "image_url": "https://example.com/story.jpg",
  "media_type": "STORIES",
  "access_token": "page_access_token"
}
```

## Instagram Graph API (Read Operations)

### 1. Get Instagram Business Account
**Endpoint**: `GET /{page_id}?fields=instagram_business_account`

### 2. Get User Media
**Endpoint**: `GET /{ig_user_id}/media`

**Parameters**:
- `fields`: Media fields to retrieve
- `limit`: Number of media items

**Response**:
```json
{
  "data": [
    {
      "id": "media_id_here",
      "media_type": "IMAGE",
      "media_url": "https://scontent.cdninstagram.com/...",
      "caption": "Photo caption",
      "timestamp": "2024-01-01T12:00:00+0000",
      "like_count": 42,
      "comments_count": 5
    }
  ]
}
```

### 3. Get Media Details
**Endpoint**: `GET /{media_id}`

**Fields Available**:
- `id`, `media_type`, `media_url`
- `caption`, `timestamp`
- `like_count`, `comments_count`
- `insights` (with proper permissions)

### 4. Get Media Comments
**Endpoint**: `GET /{media_id}/comments`

### 5. Get User Information
**Endpoint**: `GET /{ig_user_id}`

**Fields**:
- `account_type`, `media_count`
- `followers_count`, `follows_count`
- `name`, `username`, `profile_picture_url`

## Media Requirements

### Photos
- **Format**: JPEG, PNG
- **Size**: Max 8MB
- **Dimensions**: Min 320px, max 1440px
- **Aspect Ratio**: 0.8 to 1.91

### Videos
- **Format**: MP4, MOV
- **Size**: Max 100MB
- **Duration**: 3-60 seconds (feed), up to 15 seconds (stories)
- **Dimensions**: Min 320px width
- **Aspect Ratio**: 0.8 to 1.91

### Carousels
- **Items**: 2-10 photos/videos
- **Mixed Media**: Photos and videos can be combined
- **Requirements**: Same as individual media

## Insights and Analytics

### 1. Get Media Insights
**Endpoint**: `GET /{media_id}/insights`

**Metrics Available**:
- `impressions`: Total views
- `reach`: Unique accounts reached
- `engagement`: Total interactions
- `saved`: Number of saves

### 2. Get User Insights
**Endpoint**: `GET /{ig_user_id}/insights`

**Metrics**:
- `audience_gender_age`
- `audience_locale`
- `audience_country`
- `online_followers`

## Error Handling
**Common Error Codes**:
- `100`: Invalid parameter
- `190`: Invalid OAuth access token
- `200`: Insufficient permissions
- `368`: Temporarily blocked
- `613`: Rate limit exceeded

**Error Response**:
```json
{
  "error": {
    "message": "Invalid parameter",
    "type": "OAuthException",
    "code": 100,
    "fbtrace_id": "trace_id"
  }
}
```

## Rate Limits
- **Media Publishing**: 25 posts per day per Instagram account
- **API Calls**: 200 calls per hour per user
- **Stories**: 100 stories per day
- **Comments**: Limited by Instagram's spam detection

## Content Guidelines
- Follow Instagram Community Guidelines
- No spam or misleading content
- Appropriate hashtags (max 30)
- Respect copyright and intellectual property
- No prohibited content categories
- Authentic and original content preferred

## Limitations
- **Personal Accounts**: Cannot use APIs (Basic Display discontinued)
- **Publishing**: Only through business accounts
- **Stories**: Limited customization options
- **Live Content**: Not supported via API
- **Shopping Tags**: Limited API support
- **Filters**: Not available via API

## Alternative Solutions
Since Basic Display API is discontinued:

### 1. Instagram Business Account
- Convert personal to business account
- Connect to Facebook Page
- Use Content Publishing API

### 2. Third-Party Services
- **Later**: Social media scheduling
- **Buffer**: Multi-platform posting
- **Hootsuite**: Social media management
- **Sprout Social**: Enterprise solutions

### 3. Manual Methods
- Instagram Creator Studio
- Facebook Business Suite
- Mobile app scheduling features

## Best Practices
1. Use high-quality images and videos
2. Write engaging captions
3. Use relevant hashtags strategically
4. Post consistently
5. Engage with comments promptly
6. Monitor insights and analytics
7. Follow Instagram's algorithm best practices
8. Respect rate limits and guidelines

## SDKs and Libraries
- **PHP**: Facebook SDK for PHP
- **JavaScript**: Facebook SDK for JavaScript
- **Python**: facebook-sdk
- **Java**: Facebook4J
- **Ruby**: koala

## Migration from Basic Display API
1. Convert to Instagram Business Account
2. Connect to Facebook Page
3. Update app permissions
4. Implement Content Publishing API
5. Test thoroughly before production

## Useful Resources
- Instagram Platform Documentation: https://developers.facebook.com/docs/instagram-api/
- Instagram Business Help: https://help.instagram.com/business/
- Facebook for Developers: https://developers.facebook.com/
- Instagram Creator Studio: https://business.facebook.com/creatorstudio/
- Community Guidelines: https://help.instagram.com/477434105621119/
