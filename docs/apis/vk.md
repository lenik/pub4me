# VK API Documentation

## Overview
VK (ВКонтакте) is Russia's largest social networking platform. It provides comprehensive APIs for posting, messaging, and social interactions.

## Authentication
- **OAuth 2.0**: Required for user operations
- **Access Token**: User authorization token
- **App ID/Secret**: Application credentials
- **Permissions**: Granular permission system

## Base URL
```
https://api.vk.com/method/
```

## Authentication Setup

### 1. Create VK Application
1. Go to https://vk.com/apps?act=manage
2. Create new application
3. Get App ID and Secure Key
4. Configure settings and permissions

### 2. OAuth 2.0 Flow
**Authorization URL**:
```
https://oauth.vk.com/authorize?client_id={app_id}&display=page&redirect_uri={redirect_uri}&scope={permissions}&response_type=code&v={api_version}
```

**Token Exchange**:
```
GET https://oauth.vk.com/access_token?client_id={app_id}&client_secret={client_secret}&redirect_uri={redirect_uri}&code={auth_code}
```

## Core Operations

### 1. Post to Wall
**Method**: `wall.post`

**Parameters**:
- `access_token`: User access token (required)
- `owner_id`: Wall owner ID (negative for groups)
- `from_group`: Post from group (1) or user (0)
- `message`: Post text
- `attachments`: Media attachments
- `services`: External services to post to
- `signed`: Add signature (for group posts)
- `publish_date`: Schedule post (Unix timestamp)
- `lat`: Latitude
- `long`: Longitude
- `place_id`: Location ID
- `post_id`: Post ID (for editing)

**Request**:
```bash
curl "https://api.vk.com/method/wall.post" \
  -d "access_token=ACCESS_TOKEN" \
  -d "message=Hello VK! Привет ВКонтакте!" \
  -d "v=5.131"
```

**Response**:
```json
{
  "response": {
    "post_id": 456239
  }
}
```

### 2. Upload Photo
**Method**: `photos.getWallUploadServer`

**Process**:
1. Get upload server URL
2. Upload photo to server
3. Save photo using `photos.saveWallPhoto`
4. Use photo in wall post

**Step 1 - Get Upload Server**:
```bash
curl "https://api.vk.com/method/photos.getWallUploadServer" \
  -d "access_token=ACCESS_TOKEN" \
  -d "v=5.131"
```

**Step 2 - Upload Photo**:
```bash
curl -F "photo=@image.jpg" "UPLOAD_URL_FROM_STEP1"
```

**Step 3 - Save Photo**:
```bash
curl "https://api.vk.com/method/photos.saveWallPhoto" \
  -d "access_token=ACCESS_TOKEN" \
  -d "photo=PHOTO_DATA_FROM_STEP2" \
  -d "server=SERVER_FROM_STEP2" \
  -d "hash=HASH_FROM_STEP2" \
  -d "v=5.131"
```

### 3. Get Wall Posts
**Method**: `wall.get`

**Parameters**:
- `access_token`: Access token
- `owner_id`: Wall owner ID
- `domain`: Domain name instead of owner_id
- `offset`: Offset for pagination
- `count`: Number of posts (max 100)
- `filter`: Filter type (owner, others, all, suggests)
- `extended`: Return extended info (0 or 1)
- `fields`: Additional fields to return

### 4. Delete Wall Post
**Method**: `wall.delete`

**Parameters**:
- `access_token`: Access token
- `owner_id`: Wall owner ID
- `post_id`: Post ID to delete

### 5. Edit Wall Post
**Method**: `wall.edit`

**Parameters**:
- `access_token`: Access token
- `owner_id`: Wall owner ID
- `post_id`: Post ID to edit
- `message`: New message text
- `attachments`: New attachments

### 6. Get User Information
**Method**: `users.get`

**Parameters**:
- `access_token`: Access token
- `user_ids`: User IDs (comma-separated)
- `fields`: Additional fields to return
- `name_case`: Name case (nom, gen, dat, acc, ins, abl)

**Response**:
```json
{
  "response": [
    {
      "id": 1,
      "first_name": "Павел",
      "last_name": "Дуров",
      "is_closed": false,
      "can_access_closed": true,
      "photo_50": "https://vk.com/images/camera_50.png",
      "photo_100": "https://vk.com/images/camera_100.png",
      "online": 0
    }
  ]
}
```

### 7. Send Message
**Method**: `messages.send`

**Parameters**:
- `access_token`: Access token
- `user_id`: Recipient user ID
- `random_id`: Random ID to prevent duplicates
- `peer_id`: Conversation ID
- `domain`: User domain
- `chat_id`: Chat ID
- `user_ids`: Multiple recipients
- `message`: Message text
- `lat`: Latitude
- `long`: Longitude
- `attachment`: Attachments
- `reply_to`: Message ID to reply to
- `forward_messages`: Messages to forward
- `sticker_id`: Sticker ID
- `keyboard`: Keyboard JSON
- `payload`: Additional data
- `dont_parse_links`: Don't parse links (0 or 1)
- `disable_mentions`: Disable mentions (0 or 1)

## Groups API

### 1. Get Group Information
**Method**: `groups.getById`

**Parameters**:
- `access_token`: Access token
- `group_ids`: Group IDs
- `group_id`: Single group ID
- `fields`: Additional fields

### 2. Post to Group Wall
Use `wall.post` with negative `owner_id`:
```bash
curl "https://api.vk.com/method/wall.post" \
  -d "access_token=ACCESS_TOKEN" \
  -d "owner_id=-GROUP_ID" \
  -d "from_group=1" \
  -d "message=Group post message" \
  -d "v=5.131"
```

### 3. Get Group Members
**Method**: `groups.getMembers`

**Parameters**:
- `access_token`: Access token
- `group_id`: Group ID
- `sort`: Sort order (id_asc, id_desc, time_asc, time_desc)
- `offset`: Offset for pagination
- `count`: Number of members (max 1000)
- `fields`: Additional user fields
- `filter`: Filter (friends, unsure, managers)

## Comments

### 1. Get Comments
**Method**: `wall.getComments`

**Parameters**:
- `access_token`: Access token
- `owner_id`: Wall owner ID
- `post_id`: Post ID
- `need_likes`: Include likes info (0 or 1)
- `start_comment_id`: Start from comment ID
- `offset`: Offset for pagination
- `count`: Number of comments (max 100)
- `sort`: Sort order (asc, desc)
- `preview_length`: Preview length
- `extended`: Extended info (0 or 1)
- `fields`: Additional fields
- `comment_id`: Specific comment ID
- `thread_items_count`: Thread items count

### 2. Create Comment
**Method**: `wall.createComment`

**Parameters**:
- `access_token`: Access token
- `owner_id`: Wall owner ID
- `post_id`: Post ID
- `from_group`: Comment from group (0 or 1)
- `message`: Comment text
- `reply_to_comment`: Comment ID to reply to
- `attachments`: Attachments
- `sticker_id`: Sticker ID
- `guid`: Unique identifier

### 3. Delete Comment
**Method**: `wall.deleteComment`

**Parameters**:
- `access_token`: Access token
- `owner_id`: Wall owner ID
- `comment_id`: Comment ID to delete

## Rate Limits
- **Requests per second**: 3 requests per second per token
- **Daily limits**: Varies by method and app type
- **User limits**: Per-user rate limiting
- **Group limits**: Additional limits for group operations

## Error Handling
**Error Response Format**:
```json
{
  "error": {
    "error_code": 5,
    "error_msg": "User authorization failed: access_token was given to another ip address.",
    "request_params": [
      {
        "key": "oauth",
        "value": "1"
      },
      {
        "key": "method",
        "value": "wall.post"
      }
    ]
  }
}
```

**Common Error Codes**:
- `1`: Unknown error
- `2`: Application is disabled
- `3`: Unknown method
- `4`: Incorrect signature
- `5`: User authorization failed
- `6`: Too many requests per second
- `7`: Permission denied
- `8`: Invalid request
- `9`: Flood control
- `10`: Internal server error
- `14`: Captcha needed
- `15`: Access denied
- `17`: Validation required
- `18`: User was deleted or banned
- `100`: One of the parameters specified was missing or invalid
- `113`: Invalid user id
- `214`: Access to adding post denied

## Permissions (Scope)
- `notify`: Send notifications
- `friends`: Access to friends
- `photos`: Access to photos
- `audio`: Access to audio
- `video`: Access to video
- `stories`: Access to stories
- `pages`: Manage pages
- `status`: Access to status
- `notes`: Access to notes
- `messages`: Access to messages
- `wall`: Access to wall
- `ads`: Access to ads
- `offline`: Access when offline
- `docs`: Access to docs
- `groups`: Access to groups
- `notifications`: Access to notifications
- `stats`: Access to statistics
- `email`: Access to email

## Best Practices
1. **API Version**: Always specify API version (v=5.131)
2. **Rate Limiting**: Respect rate limits (3 req/sec)
3. **Error Handling**: Handle errors gracefully
4. **Permissions**: Request minimal necessary permissions
5. **Caching**: Cache responses when appropriate
6. **Localization**: Support Russian language
7. **Media Optimization**: Optimize images for mobile
8. **Community Guidelines**: Follow VK community standards

## SDKs and Libraries
- **Python**: vk-api, pyvk
- **JavaScript**: VK SDK for JavaScript
- **PHP**: VK SDK for PHP
- **Java**: VK SDK for Java
- **iOS**: VK SDK for iOS
- **Android**: VK SDK for Android
- **C#**: VkNet

## Useful Resources
- VK Developers: https://dev.vk.com/
- API Documentation: https://dev.vk.com/method
- Community: https://vk.com/dev
- SDKs: https://dev.vk.com/libraries
- App Management: https://vk.com/apps?act=manage
