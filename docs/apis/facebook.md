# Facebook Graph API Documentation

## Overview
Facebook's Graph API allows developers to read and write data to Facebook's social graph. It supports posting to pages, managing content, and accessing insights. The API uses OAuth 2.0 for authentication.

## Authentication
- **OAuth 2.0**: Required for all operations
- **Access Tokens**: User tokens and Page tokens
- **App Review**: Required for most permissions
- **Business Verification**: Required for certain features

## Base URL
```
https://graph.facebook.com/v19.0/
```

## Authentication Setup

### 1. Create Facebook App
1. Go to https://developers.facebook.com/
2. Create new app
3. Add Facebook Login product
4. Configure OAuth settings
5. Get App ID and App Secret

### 2. OAuth 2.0 Flow
**Authorization URL**:
```
https://www.facebook.com/v19.0/dialog/oauth?client_id={app_id}&redirect_uri={redirect_uri}&scope={permissions}
```

**Token Exchange**:
```
GET https://graph.facebook.com/v19.0/oauth/access_token?client_id={app_id}&redirect_uri={redirect_uri}&client_secret={app_secret}&code={code}
```

### 3. Page Access Token
```
GET /{user_id}/accounts?access_token={user_access_token}
```

**Response**:
```json
{
  "data": [
    {
      "access_token": "page_access_token_here",
      "category": "Business",
      "name": "Page Name",
      "id": "page_id_here",
      "tasks": ["ADVERTISE", "ANALYZE", "CREATE_CONTENT", "MANAGE", "MODERATE"]
    }
  ]
}
```

## Required Permissions
- `pages_manage_posts`: Post to pages
- `pages_read_engagement`: Read page insights
- `pages_show_list`: Access page list
- `publish_to_groups`: Post to groups (if applicable)

## Core Operations

### 1. Post to Page Feed
**Endpoint**: `POST /{page_id}/feed`

**Headers**:
```
Authorization: Bearer {page_access_token}
Content-Type: application/json
```

**Request Body** (Text Post):
```json
{
  "message": "Hello from our page! #facebook #social",
  "access_token": "page_access_token"
}
```

**Request Body** (Link Post):
```json
{
  "message": "Check out this article!",
  "link": "https://example.com/article",
  "access_token": "page_access_token"
}
```

**Request Body** (Photo Post):
```json
{
  "message": "Beautiful sunset today!",
  "url": "https://example.com/photo.jpg",
  "access_token": "page_access_token"
}
```

**Response**:
```json
{
  "id": "page_id_post_id"
}
```

### 2. Get Post Details
**Endpoint**: `GET /{post_id}`

**Parameters**:
- `fields`: Comma-separated list of fields to retrieve
- `access_token`: Page access token

**Response**:
```json
{
  "id": "page_id_post_id",
  "message": "Hello from our page!",
  "created_time": "2024-01-01T12:00:00+0000",
  "from": {
    "name": "Page Name",
    "id": "page_id"
  },
  "likes": {
    "data": [],
    "summary": {
      "total_count": 42
    }
  },
  "comments": {
    "data": [],
    "summary": {
      "total_count": 5
    }
  }
}
```

### 3. Delete Post
**Endpoint**: `DELETE /{post_id}`

**Parameters**:
- `access_token`: Page access token

**Response**:
```json
{
  "success": true
}
```

**Note**: Only posts created by your app can be deleted.

### 4. Update Post
**Endpoint**: `POST /{post_id}`

**Request Body**:
```json
{
  "message": "Updated post content",
  "access_token": "page_access_token"
}
```

### 5. Get Page Posts
**Endpoint**: `GET /{page_id}/posts`

**Parameters**:
- `fields`: Post fields to retrieve
- `limit`: Number of posts (max 100)
- `since`: Unix timestamp or strtotime data value
- `until`: Unix timestamp or strtotime data value

**Response**:
```json
{
  "data": [
    {
      "id": "page_id_post_id",
      "message": "Post content",
      "created_time": "2024-01-01T12:00:00+0000"
    }
  ],
  "paging": {
    "previous": "previous_page_url",
    "next": "next_page_url"
  }
}
```

### 6. Post Photo
**Endpoint**: `POST /{page_id}/photos`

**Request Body** (multipart/form-data):
```
source: [binary_image_data]
message: Photo caption here
access_token: page_access_token
```

### 7. Post Video
**Endpoint**: `POST /{page_id}/videos`

**Request Body** (multipart/form-data):
```
source: [binary_video_data]
description: Video description
access_token: page_access_token
```

## Page Information

### 1. Get Page Details
**Endpoint**: `GET /{page_id}`

**Fields Available**:
- `id`, `name`, `category`
- `about`, `description`
- `fan_count`, `followers_count`
- `website`, `phone`
- `location`, `hours`

### 2. Get Page Insights
**Endpoint**: `GET /{page_id}/insights`

**Parameters**:
- `metric`: Specific metrics to retrieve
- `period`: "day", "week", "days_28"
- `since`: Start date
- `until`: End date

**Common Metrics**:
- `page_impressions`
- `page_reach`
- `page_engaged_users`
- `page_post_engagements`

## Comments and Reactions

### 1. Get Post Comments
**Endpoint**: `GET /{post_id}/comments`

### 2. Reply to Comment
**Endpoint**: `POST /{comment_id}/comments`

**Request Body**:
```json
{
  "message": "Thanks for your comment!",
  "access_token": "page_access_token"
}
```

### 3. Get Post Reactions
**Endpoint**: `GET /{post_id}/reactions`

**Reaction Types**:
- `LIKE`, `LOVE`, `WOW`
- `HAHA`, `SAD`, `ANGRY`
- `CARE`, `PRIDE`

## Error Handling
**Error Response Format**:
```json
{
  "error": {
    "message": "Error description",
    "type": "OAuthException",
    "code": 190,
    "error_subcode": 460,
    "fbtrace_id": "trace_id_here"
  }
}
```

**Common Error Codes**:
- `190`: Invalid OAuth access token
- `200`: Insufficient permissions
- `368`: Temporarily blocked for policies violations
- `613`: Rate limit exceeded

## Rate Limits
- **Page Posts**: 200 posts per hour per page
- **API Calls**: Varies by app usage level
- **User Actions**: Limited by Facebook's spam detection
- **Business Verification**: Higher limits for verified businesses

## Content Policies
- Follow Facebook Community Standards
- No spam or misleading content
- Respect intellectual property
- Appropriate content for audience
- No prohibited content categories

## Publishing Options

### 1. Scheduled Posts
**Request Body**:
```json
{
  "message": "Scheduled post content",
  "scheduled_publish_time": 1640995200,
  "published": false,
  "access_token": "page_access_token"
}
```

### 2. Unpublished Posts (Drafts)
**Request Body**:
```json
{
  "message": "Draft post content",
  "published": false,
  "access_token": "page_access_token"
}
```

## Webhooks
**Available Subscriptions**:
- `feed`: New posts and updates
- `mention`: Page mentions
- `message_deliveries`: Message delivery status

**Setup**:
1. Configure webhook URL in app settings
2. Subscribe to page events
3. Verify webhook endpoint

## Best Practices
1. Use page access tokens for page operations
2. Handle rate limits gracefully
3. Cache page information
4. Monitor post performance
5. Engage with comments promptly
6. Follow content guidelines
7. Use appropriate post timing
8. Include relevant hashtags and mentions

## SDKs and Libraries
- **PHP**: Facebook SDK for PHP
- **JavaScript**: Facebook SDK for JavaScript
- **Python**: facebook-sdk, pyfacebook
- **Java**: Facebook4J
- **Ruby**: koala, fb_graph2
- **C#**: Facebook C# SDK

## Migration Notes
- **API Versioning**: Use latest stable version
- **Deprecated Features**: Check changelog regularly
- **App Review**: Required for production use
- **Business Verification**: Needed for advanced features

## Useful Resources
- Developer Documentation: https://developers.facebook.com/docs/
- Graph API Explorer: https://developers.facebook.com/tools/explorer/
- App Dashboard: https://developers.facebook.com/apps/
- Business Help Center: https://www.facebook.com/business/help
- Community Standards: https://www.facebook.com/communitystandards/
