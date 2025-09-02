# Mastodon API Documentation

## Overview
Mastodon is a decentralized social network built on ActivityPub protocol. Each instance has its own API, but they follow the same specification. The API is RESTful and supports OAuth2 authentication.

## Authentication
- **OAuth2**: Required for most operations
- **Access Token**: Bearer token for API requests
- **Application Registration**: Required per instance

## Base URL
```
https://{instance_domain}/api/v1/
```
Example: `https://mastodon.social/api/v1/`

## Core Operations

### 1. Post Status (Toot)
**Endpoint**: `POST /statuses`

**Headers**:
```
Authorization: Bearer {access_token}
Content-Type: application/json
```

**Request Body**:
```json
{
  "status": "Hello Mastodon! #introduction",
  "visibility": "public",
  "sensitive": false,
  "spoiler_text": "",
  "in_reply_to_id": null,
  "media_ids": [],
  "poll": {
    "options": ["Option 1", "Option 2"],
    "expires_in": 86400,
    "multiple": false,
    "hide_totals": false
  },
  "language": "en"
}
```

**Parameters**:
- `status` (required): Text content (max 500 chars default)
- `visibility`: "public", "unlisted", "private", "direct"
- `sensitive`: Boolean for sensitive content
- `spoiler_text`: Content warning text
- `in_reply_to_id`: ID of status being replied to
- `media_ids`: Array of media attachment IDs
- `poll`: Poll configuration object
- `language`: ISO 639-1 language code

**Response**:
```json
{
  "id": "109348347",
  "created_at": "2024-01-01T12:00:00.000Z",
  "in_reply_to_id": null,
  "in_reply_to_account_id": null,
  "sensitive": false,
  "spoiler_text": "",
  "visibility": "public",
  "language": "en",
  "uri": "https://mastodon.social/users/username/statuses/109348347",
  "url": "https://mastodon.social/@username/109348347",
  "replies_count": 0,
  "reblogs_count": 0,
  "favourites_count": 0,
  "content": "<p>Hello Mastodon! <a href=\"https://mastodon.social/tags/introduction\">#introduction</a></p>",
  "account": {
    "id": "1",
    "username": "username",
    "acct": "username",
    "display_name": "Display Name"
  }
}
```

### 2. Delete Status
**Endpoint**: `DELETE /statuses/{id}`

**Headers**:
```
Authorization: Bearer {access_token}
```

**Response**:
```json
{
  "id": "109348347",
  "created_at": "2024-01-01T12:00:00.000Z",
  "content": "Hello Mastodon!",
  "visibility": "public"
}
```

### 3. Get Status
**Endpoint**: `GET /statuses/{id}`

**Response**: Same format as post status response

### 4. Boost (Reblog) Status
**Endpoint**: `POST /statuses/{id}/reblog`

**Headers**:
```
Authorization: Bearer {access_token}
```

**Request Body**:
```json
{
  "visibility": "public"
}
```

### 5. Unboost Status
**Endpoint**: `POST /statuses/{id}/unreblog`

### 6. Favourite Status
**Endpoint**: `POST /statuses/{id}/favourite`

### 7. Unfavourite Status
**Endpoint**: `POST /statuses/{id}/unfavourite`

### 8. Bookmark Status
**Endpoint**: `POST /statuses/{id}/bookmark`

### 9. Unbookmark Status
**Endpoint**: `POST /statuses/{id}/unbookmark`

### 10. Get Status Context
**Endpoint**: `GET /statuses/{id}/context`

**Response**:
```json
{
  "ancestors": [],
  "descendants": []
}
```

### 11. Get Home Timeline
**Endpoint**: `GET /timelines/home`

**Parameters**:
- `max_id`: Get statuses older than this ID
- `since_id`: Get statuses newer than this ID
- `min_id`: Get statuses immediately newer than this ID
- `limit`: Maximum number of statuses (default: 20, max: 40)

### 12. Get Public Timeline
**Endpoint**: `GET /timelines/public`

**Parameters**:
- `local`: Boolean - only local statuses
- `remote`: Boolean - only remote statuses
- `only_media`: Boolean - only statuses with media
- `max_id`, `since_id`, `min_id`, `limit`: Same as home timeline

### 13. Get Hashtag Timeline
**Endpoint**: `GET /timelines/tag/{hashtag}`

**Parameters**: Same as public timeline

## Visibility Levels
- `public`: Visible to everyone, appears in public timelines
- `unlisted`: Visible to everyone, but not in public timelines
- `private`: Only visible to followers
- `direct`: Only visible to mentioned users

## Media Upload

### 1. Upload Media
**Endpoint**: `POST /media`

**Headers**:
```
Authorization: Bearer {access_token}
Content-Type: multipart/form-data
```

**Form Data**:
- `file`: Media file (image, video, audio)
- `description`: Alt text for accessibility
- `focus`: Focal point coordinates (x,y from -1.0 to 1.0)

**Response**:
```json
{
  "id": "22348641",
  "type": "image",
  "url": "https://files.mastodon.social/media_attachments/files/022/348/641/original/57859aede991da25.jpeg",
  "preview_url": "https://files.mastodon.social/media_attachments/files/022/348/641/small/57859aede991da25.jpeg",
  "remote_url": null,
  "text_url": "https://mastodon.social/media/2Gy2TdOFMZXq5YoLwKw",
  "meta": {
    "original": {
      "width": 640,
      "height": 480,
      "size": "640x480",
      "aspect": 1.3333333333333333
    },
    "small": {
      "width": 461,
      "height": 346,
      "size": "461x346",
      "aspect": 1.3323699421965318
    }
  },
  "description": "Alt text description",
  "blurhash": "UFBWY:8_0Jxv4mx]t8t64.%M-:IUWGWAt6M}"
}
```

## Account Operations

### 1. Get Current User Account
**Endpoint**: `GET /accounts/verify_credentials`

### 2. Update User Account
**Endpoint**: `PATCH /accounts/update_credentials`

### 3. Get Account
**Endpoint**: `GET /accounts/{id}`

### 4. Follow Account
**Endpoint**: `POST /accounts/{id}/follow`

### 5. Unfollow Account
**Endpoint**: `POST /accounts/{id}/unfollow`

### 6. Get Account Statuses
**Endpoint**: `GET /accounts/{id}/statuses`

## Search

### 1. Search
**Endpoint**: `GET /search`

**Parameters**:
- `q`: Search query (required)
- `type`: "accounts", "hashtags", "statuses"
- `resolve`: Boolean - resolve remote resources
- `limit`: Maximum results per type
- `offset`: Pagination offset

**Response**:
```json
{
  "accounts": [],
  "statuses": [],
  "hashtags": []
}
```

## Rate Limits
- **Status Creation**: 300 per 15 minutes
- **Status Deletion**: 300 per 15 minutes
- **Follows**: 400 per 24 hours
- **General API**: 300 per 15 minutes per endpoint

## Error Codes
- `400`: Bad Request
- `401`: Unauthorized
- `403`: Forbidden
- `404`: Not Found
- `422`: Unprocessable Entity
- `429`: Too Many Requests
- `500`: Internal Server Error

## OAuth2 Setup

### 1. Register Application
**Endpoint**: `POST /apps`

**Request Body**:
```json
{
  "client_name": "Your App Name",
  "redirect_uris": "urn:ietf:wg:oauth:2.0:oob",
  "scopes": "read write follow push",
  "website": "https://yourapp.com"
}
```

### 2. Authorization Flow
1. Redirect user to: `https://instance/oauth/authorize?client_id={id}&scope=read+write+follow&redirect_uri={uri}&response_type=code`
2. User authorizes and gets authorization code
3. Exchange code for token: `POST /oauth/token`

## Scopes
- `read`: Read data
- `write`: Write data
- `follow`: Follow/unfollow accounts
- `push`: Receive push notifications

## Instance-Specific Features
- **Character Limit**: Varies by instance (default: 500)
- **Media Limits**: File size and type restrictions
- **Custom Emojis**: Instance-specific emoji
- **Local Timeline**: Instance-only posts
- **Content Policies**: Instance moderation rules

## Best Practices
1. Respect instance rules and character limits
2. Use content warnings appropriately
3. Add alt text to media
4. Handle rate limits gracefully
5. Cache instance information
6. Support multiple instances
7. Use appropriate visibility levels
8. Implement proper OAuth2 flow

## SDKs and Libraries
- **Python**: Mastodon.py
- **JavaScript**: megalodon, masto.js
- **Ruby**: mastodon-api
- **PHP**: mastodon-api-php
- **Go**: go-mastodon
- **Rust**: mammut

## Useful Resources
- Official Documentation: https://docs.joinmastodon.org/
- API Reference: https://docs.joinmastodon.org/methods/
- Instance List: https://joinmastodon.org/servers
- Developer Applications: Available in instance settings
- ActivityPub Specification: https://www.w3.org/TR/activitypub/
