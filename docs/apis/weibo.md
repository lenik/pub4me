# Weibo API Documentation

## Overview
Weibo (微博) is China's largest microblogging platform, similar to Twitter. It provides APIs for posting, reading content, and managing user interactions.

## Authentication
- **OAuth 2.0**: Required for user operations
- **App Key/Secret**: Application credentials
- **Access Token**: User authorization token
- **App Review**: Required for production use

## Base URL
```
https://api.weibo.com/2/
```

## Authentication Setup

### 1. Register Application
1. Go to https://open.weibo.com/
2. Create new application
3. Get App Key and App Secret
4. Configure callback URLs

### 2. OAuth 2.0 Flow
**Authorization URL**:
```
https://api.weibo.com/oauth2/authorize?client_id={app_key}&response_type=code&redirect_uri={callback_url}
```

**Token Exchange**:
```
POST https://api.weibo.com/oauth2/access_token
Content-Type: application/x-www-form-urlencoded

client_id={app_key}&client_secret={app_secret}&grant_type=authorization_code&code={auth_code}&redirect_uri={callback_url}
```

## Core Operations

### 1. Post Status Update
**Endpoint**: `POST /statuses/update.json`

**Parameters**:
- `access_token`: User access token (required)
- `status`: Status content (required, max 140 characters)
- `visible`: Visibility (0=all, 1=friends, 2=self)
- `list_id`: Specific group ID for visibility
- `lat`: Latitude for location
- `long`: Longitude for location
- `annotations`: Additional metadata

**Request**:
```bash
curl -X POST "https://api.weibo.com/2/statuses/update.json" \
  -d "access_token=ACCESS_TOKEN" \
  -d "status=Hello Weibo! 你好微博！"
```

**Response**:
```json
{
  "created_at": "Tue May 31 17:46:55 +0800 2024",
  "id": 4976424137045442,
  "mid": "4976424137045442",
  "idstr": "4976424137045442",
  "text": "Hello Weibo! 你好微博！",
  "source": "<a href=\"http://app.weibo.com/\" rel=\"nofollow\">微博网页版</a>",
  "favorited": false,
  "truncated": false,
  "in_reply_to_status_id": "",
  "in_reply_to_user_id": "",
  "in_reply_to_screen_name": "",
  "pic_urls": [],
  "geo": null,
  "user": {
    "id": 1404376560,
    "screen_name": "username",
    "name": "Display Name"
  },
  "reposts_count": 0,
  "comments_count": 0,
  "attitudes_count": 0
}
```

### 2. Post with Image
**Endpoint**: `POST /statuses/upload.json`

**Parameters**:
- `access_token`: User access token
- `status`: Status text
- `pic`: Image file (multipart/form-data)

### 3. Get User Timeline
**Endpoint**: `GET /statuses/user_timeline.json`

**Parameters**:
- `access_token`: Access token
- `uid`: User ID
- `screen_name`: Username
- `since_id`: Return results newer than this ID
- `max_id`: Return results older than this ID
- `count`: Number of statuses (max 200)
- `page`: Page number

### 4. Get Public Timeline
**Endpoint**: `GET /statuses/public_timeline.json`

### 5. Delete Status
**Endpoint**: `POST /statuses/destroy.json`

**Parameters**:
- `access_token`: Access token
- `id`: Status ID to delete

### 6. Repost Status
**Endpoint**: `POST /statuses/repost.json`

**Parameters**:
- `access_token`: Access token
- `id`: Status ID to repost
- `status`: Additional comment
- `is_comment`: Whether to comment on original (0=no, 1=yes)

### 7. Get User Information
**Endpoint**: `GET /users/show.json`

**Parameters**:
- `access_token`: Access token
- `uid`: User ID
- `screen_name`: Username

**Response**:
```json
{
  "id": 1404376560,
  "idstr": "1404376560",
  "screen_name": "username",
  "name": "Display Name",
  "province": "11",
  "city": "1",
  "location": "北京",
  "description": "User bio",
  "url": "http://blog.example.com",
  "profile_image_url": "http://tp1.sinaimg.cn/1404376560/50/0/1",
  "cover_image_phone": "http://ww1.sinaimg.cn/crop.0.0.640.640.1000/abcdef.jpg",
  "profile_url": "http://u.weibo.com/1404376560",
  "domain": "username",
  "weihao": "",
  "gender": "m",
  "followers_count": 120,
  "friends_count": 183,
  "statuses_count": 79,
  "favourites_count": 4,
  "created_at": "Fri Aug 28 00:00:00 +0800 2009",
  "following": false,
  "allow_all_act_msg": false,
  "geo_enabled": true,
  "verified": false,
  "verified_type": -1,
  "remark": "",
  "allow_all_comment": true,
  "avatar_large": "http://tp1.sinaimg.cn/1404376560/180/0/1",
  "verified_reason": "",
  "follow_me": false,
  "online_status": 0,
  "bi_followers_count": 46
}
```

## Comments

### 1. Get Comments
**Endpoint**: `GET /comments/show.json`

**Parameters**:
- `access_token`: Access token
- `id`: Status ID
- `since_id`: Return comments newer than this ID
- `max_id`: Return comments older than this ID
- `count`: Number of comments (max 200)
- `page`: Page number

### 2. Post Comment
**Endpoint**: `POST /comments/create.json`

**Parameters**:
- `access_token`: Access token
- `comment`: Comment text
- `id`: Status ID to comment on
- `comment_ori`: Whether to comment on original status (0=no, 1=yes)

### 3. Delete Comment
**Endpoint**: `POST /comments/destroy.json`

**Parameters**:
- `access_token`: Access token
- `cid`: Comment ID

## Search

### 1. Search Statuses
**Endpoint**: `GET /search/statuses.json`

**Parameters**:
- `access_token`: Access token
- `q`: Search query
- `count`: Number of results (max 50)
- `page`: Page number

### 2. Search Users
**Endpoint**: `GET /search/users.json`

**Parameters**:
- `access_token`: Access token
- `q`: Search query
- `count`: Number of results (max 20)

## Rate Limits
- **Hourly Limits**: Varies by endpoint and app level
- **Daily Limits**: Overall daily quotas
- **User Limits**: Per-user rate limiting
- **App Level**: Different limits for different app tiers

## Error Handling
**Error Response Format**:
```json
{
  "error_code": 20003,
  "error": "User does not exists!",
  "request": "/2/users/show.json"
}
```

**Common Error Codes**:
- `10001`: System error
- `10003`: Remote service error
- `10004`: IP limit
- `10005`: Permission denied
- `10006`: Source parameter missing
- `10008`: Parameter error
- `10009`: Task over limit
- `10010`: Job expired
- `10011`: RPC error
- `10012`: Illegal request
- `10013`: Not authorized
- `10014`: Invalid parameters
- `10016`: Request expired
- `10017`: Parameter missing
- `10018`: Request limit exceeded
- `20003`: User does not exist
- `20005`: User not found
- `20012`: Input text too long
- `20013`: Input text illegal
- `20014`: Image too large
- `20016`: Image type error
- `20017`: Image illegal
- `20019`: Content illegal
- `20031`: Need captcha
- `20032`: Update success but need captcha

## Content Guidelines
- **Character Limit**: 140 characters (Chinese characters count as 1)
- **Image Support**: JPEG, PNG, GIF formats
- **Video Support**: Limited video upload capabilities
- **Content Policy**: Follow Weibo community guidelines
- **Censorship**: Content subject to Chinese internet regulations

## Best Practices
1. **Character Counting**: Properly count Chinese characters
2. **Image Optimization**: Optimize images for mobile viewing
3. **Hashtags**: Use # for hashtags (#话题#)
4. **Mentions**: Use @ for user mentions (@username)
5. **Timing**: Post during peak Chinese social media hours
6. **Localization**: Use appropriate Chinese language and culture
7. **Compliance**: Follow Chinese internet regulations

## SDKs and Libraries
- **Python**: weibo-python, sinaweibopy
- **Java**: weibo4j
- **PHP**: saetv2
- **JavaScript**: weibo-js-sdk
- **iOS**: Weibo SDK for iOS
- **Android**: Weibo SDK for Android

## Useful Resources
- Weibo Open Platform: https://open.weibo.com/
- API Documentation: https://open.weibo.com/wiki/
- Developer Tools: https://open.weibo.com/tools/
- SDK Downloads: https://open.weibo.com/wiki/SDK
- Community Guidelines: https://weibo.com/signup/v5/protocol
