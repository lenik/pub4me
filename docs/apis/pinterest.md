# Pinterest API Documentation

## Overview
Pinterest's API allows developers to create pins, manage boards, and access user data. The API uses OAuth 2.0 for authentication and focuses heavily on visual content sharing.

## Authentication
- **OAuth 2.0**: Required for all operations
- **Access Token**: Bearer token for API requests
- **App Review**: Required for production use
- **Rate Limiting**: Varies by endpoint and user level

## Base URL
```
https://api.pinterest.com/v5/
```

## Authentication Setup

### 1. Create Pinterest App
1. Go to https://developers.pinterest.com/
2. Create new app
3. Configure OAuth settings
4. Get App ID and App Secret

### 2. OAuth 2.0 Flow
**Authorization URL**:
```
https://www.pinterest.com/oauth/?client_id={client_id}&redirect_uri={redirect_uri}&response_type=code&scope={scopes}
```

**Token Exchange**:
```
POST https://api.pinterest.com/v5/oauth/token
Content-Type: application/x-www-form-urlencoded

grant_type=authorization_code&client_id={client_id}&client_secret={client_secret}&code={code}
```

**Response**:
```json
{
  "access_token": "bearer_token_here",
  "token_type": "bearer",
  "scope": "boards:read,pins:read,pins:write"
}
```

## Scopes
- `boards:read`: Read board information
- `boards:write`: Create and modify boards
- `pins:read`: Read pin information
- `pins:write`: Create and modify pins
- `user_accounts:read`: Read user profile information

## Core Operations

### 1. Create Pin
**Endpoint**: `POST /pins`

**Headers**:
```
Authorization: Bearer {access_token}
Content-Type: application/json
```

**Request Body**:
```json
{
  "link": "https://example.com/article",
  "title": "Amazing Article Title",
  "description": "Check out this amazing article! #inspiration #diy",
  "board_id": "board_id_here",
  "media_source": {
    "source_type": "image_url",
    "url": "https://example.com/image.jpg"
  }
}
```

**Alternative Media Source** (Base64):
```json
{
  "media_source": {
    "source_type": "image_base64",
    "data": "base64_encoded_image_data",
    "content_type": "image/jpeg"
  }
}
```

**Response**:
```json
{
  "id": "pin_id_here",
  "created_at": "2024-01-01T12:00:00",
  "link": "https://example.com/article",
  "title": "Amazing Article Title",
  "description": "Check out this amazing article! #inspiration #diy",
  "board_id": "board_id_here",
  "board_section_id": null,
  "media": {
    "media_type": "image",
    "images": {
      "150x150": {
        "width": 150,
        "height": 150,
        "url": "https://i.pinimg.com/150x150/..."
      },
      "400x300": {
        "width": 400,
        "height": 300,
        "url": "https://i.pinimg.com/400x300/..."
      }
    }
  }
}
```

### 2. Get Pin
**Endpoint**: `GET /pins/{pin_id}`

**Parameters**:
- `pin_metrics`: Include analytics data
- `ad_account_id`: For advertising metrics

### 3. Update Pin
**Endpoint**: `PATCH /pins/{pin_id}`

**Request Body**:
```json
{
  "title": "Updated Pin Title",
  "description": "Updated description with new hashtags #updated",
  "link": "https://example.com/new-link",
  "board_id": "new_board_id"
}
```

### 4. Delete Pin
**Endpoint**: `DELETE /pins/{pin_id}`

**Response**: 204 No Content on success

### 5. Get User Pins
**Endpoint**: `GET /pins`

**Parameters**:
- `bookmark`: Pagination token
- `page_size`: Number of pins (max 250)
- `pin_filter`: "all", "default", "promoted"
- `include_protected`: Include protected pins
- `pin_metrics`: Include analytics

## Board Operations

### 1. Create Board
**Endpoint**: `POST /boards`

**Request Body**:
```json
{
  "name": "My Awesome Board",
  "description": "A collection of amazing pins",
  "privacy": "PUBLIC"
}
```

**Privacy Options**:
- `PUBLIC`: Visible to everyone
- `PROTECTED`: Visible to you and collaborators
- `SECRET`: Only visible to you

### 2. Get Board
**Endpoint**: `GET /boards/{board_id}`

### 3. Update Board
**Endpoint**: `PATCH /boards/{board_id}`

### 4. Delete Board
**Endpoint**: `DELETE /boards/{board_id}`

### 5. Get Board Pins
**Endpoint**: `GET /boards/{board_id}/pins`

### 6. Get User Boards
**Endpoint**: `GET /boards`

**Response**:
```json
{
  "items": [
    {
      "id": "board_id_here",
      "name": "My Board",
      "description": "Board description",
      "owner": {
        "username": "username"
      },
      "privacy": "PUBLIC",
      "created_at": "2024-01-01T12:00:00",
      "pin_count": 42,
      "follower_count": 100,
      "media": {
        "image_cover_url": "https://i.pinimg.com/..."
      }
    }
  ],
  "bookmark": "next_page_token"
}
```

## Board Sections

### 1. Create Board Section
**Endpoint**: `POST /boards/{board_id}/sections`

**Request Body**:
```json
{
  "name": "Section Name"
}
```

### 2. Get Board Sections
**Endpoint**: `GET /boards/{board_id}/sections`

### 3. Update Board Section
**Endpoint**: `PATCH /boards/{board_id}/sections/{section_id}`

### 4. Delete Board Section
**Endpoint**: `DELETE /boards/{board_id}/sections/{section_id}`

## User Operations

### 1. Get User Account
**Endpoint**: `GET /user_account`

**Response**:
```json
{
  "account_type": "BUSINESS",
  "profile_image": "https://i.pinimg.com/...",
  "website_url": "https://example.com",
  "username": "username",
  "about": "User bio description",
  "business_name": "Business Name",
  "follower_count": 1000,
  "following_count": 500,
  "monthly_views": 50000
}
```

### 2. Get User Websites
**Endpoint**: `GET /user_account/websites`

### 3. Verify Website
**Endpoint**: `POST /user_account/websites`

## Analytics and Insights

### 1. Get Pin Analytics
**Endpoint**: `GET /pins/{pin_id}/analytics`

**Parameters**:
- `start_date`: Analytics start date (YYYY-MM-DD)
- `end_date`: Analytics end date
- `metric_types`: Comma-separated metrics

**Metrics Available**:
- `IMPRESSION`: Pin views
- `SAVE`: Pin saves
- `PIN_CLICK`: Clicks on pin
- `OUTBOUND_CLICK`: Clicks to external link

### 2. Get User Analytics
**Endpoint**: `GET /user_account/analytics`

### 3. Get Board Analytics
**Endpoint**: `GET /boards/{board_id}/analytics`

## Search

### 1. Search Pins
**Endpoint**: `GET /search/pins`

**Parameters**:
- `query`: Search terms
- `country`: Country code (US, GB, etc.)
- `locale`: Language locale

### 2. Search Boards
**Endpoint**: `GET /search/boards`

## Media Requirements

### Images
- **Format**: JPEG, PNG, GIF, WebP
- **Size**: Max 32MB
- **Dimensions**: Min 100x100px, recommended 1000x1500px
- **Aspect Ratio**: 2:3 to 1:3.5 recommended

### Videos
- **Format**: MP4, MOV, M4V
- **Size**: Max 2GB
- **Duration**: 4 seconds to 15 minutes
- **Dimensions**: Min 240x240px, max 1920x1080px

## Rate Limits
- **Pin Creation**: 50 pins per day for new accounts
- **API Calls**: 1000 requests per hour per access token
- **Bulk Operations**: Limited batch sizes
- **Analytics**: 300 requests per day

## Error Handling
**Error Response Format**:
```json
{
  "code": 2,
  "message": "We couldn't find that board."
}
```

**Common Error Codes**:
- `1`: Internal error
- `2`: Resource not found
- `3`: Invalid parameters
- `4`: Authentication failed
- `5`: Authorization failed
- `8`: Rate limit exceeded

## Content Guidelines
- High-quality, vertical images perform best
- Clear, descriptive titles and descriptions
- Relevant keywords and hashtags
- Original or properly attributed content
- Follow Pinterest Community Guidelines
- No spam or misleading content

## Best Practices
1. Use high-quality, vertical images (2:3 aspect ratio)
2. Write compelling descriptions with keywords
3. Create themed boards for better organization
4. Pin consistently but don't spam
5. Engage with other users' content
6. Use Rich Pins when possible
7. Optimize for Pinterest SEO
8. Monitor analytics for performance insights

## Rich Pins
Rich Pins provide extra information directly on the pin:
- **Article Pins**: Headline, author, story description
- **Product Pins**: Real-time pricing, availability
- **App Pins**: Install button for mobile apps

## Webhooks
Pinterest supports webhooks for:
- Pin creation/updates
- Board creation/updates
- User account changes

**Setup**:
1. Configure webhook URL in developer dashboard
2. Verify endpoint ownership
3. Handle webhook events

## SDKs and Libraries
- **Python**: pinterest-api-sdk
- **JavaScript**: pinterest-node-api
- **PHP**: pinterest-php
- **Ruby**: pinterest-api
- **Java**: pinterest-java-sdk

## Business Features
- **Pinterest Business Account**: Enhanced analytics and advertising
- **Verified Merchant**: Special badges and features
- **Shopping Features**: Product catalogs and shopping ads
- **API for Business**: Higher rate limits and advanced features

## Useful Resources
- Developer Documentation: https://developers.pinterest.com/docs/
- Pinterest Business: https://business.pinterest.com/
- Community Guidelines: https://policy.pinterest.com/community-guidelines
- Best Practices: https://business.pinterest.com/best-practices/
- Pinterest Academy: https://business.pinterest.com/academy/
