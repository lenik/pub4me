# Twitter/X API v2 Documentation

## Overview
The X API v2 is the primary interface for interacting with X (formerly Twitter). It provides endpoints for posting tweets, managing content, and retrieving engagement data.

## Authentication
- **Bearer Token**: Required for most operations
- **OAuth 2.0**: For user context operations
- **API Key & Secret**: For app-only authentication

## Base URL
```
https://api.twitter.com/2/
```

## Core Operations

### 1. Post Tweet
**Endpoint**: `POST /tweets`

**Headers**:
```
Authorization: Bearer {bearer_token}
Content-Type: application/json
```

**Request Body**:
```json
{
  "text": "Your tweet content here",
  "media": {
    "media_ids": ["media_id_1", "media_id_2"]
  },
  "poll": {
    "options": ["Option 1", "Option 2"],
    "duration_minutes": 1440
  },
  "reply": {
    "in_reply_to_tweet_id": "tweet_id"
  },
  "geo": {
    "place_id": "place_id"
  }
}
```

**Response**:
```json
{
  "data": {
    "id": "1234567890123456789",
    "text": "Your tweet content here",
    "edit_history_tweet_ids": ["1234567890123456789"]
  }
}
```

### 2. Delete Tweet
**Endpoint**: `DELETE /tweets/{id}`

**Headers**:
```
Authorization: Bearer {bearer_token}
```

**Response**:
```json
{
  "data": {
    "deleted": true
  }
}
```

### 3. Get Tweet
**Endpoint**: `GET /tweets/{id}`

**Parameters**:
- `tweet.fields`: author_id,created_at,public_metrics,text
- `expansions`: author_id,referenced_tweets.id
- `user.fields`: username,name,verified

**Response**:
```json
{
  "data": {
    "id": "1234567890123456789",
    "text": "Tweet content",
    "author_id": "987654321",
    "created_at": "2024-01-01T12:00:00.000Z",
    "public_metrics": {
      "retweet_count": 10,
      "like_count": 50,
      "reply_count": 5,
      "quote_count": 2,
      "bookmark_count": 15,
      "impression_count": 1000
    }
  }
}
```

### 4. Get User Timeline
**Endpoint**: `GET /users/{id}/tweets`

**Parameters**:
- `max_results`: 5-100 (default: 10)
- `pagination_token`: For pagination
- `tweet.fields`: Various tweet fields
- `since_id`: Get tweets after this ID
- `until_id`: Get tweets before this ID

### 5. Search Tweets
**Endpoint**: `GET /tweets/search/recent`

**Parameters**:
- `query`: Search query (required)
- `max_results`: 10-100 (default: 10)
- `tweet.fields`: Fields to include

**Query Operators**:
- `from:username` - Tweets from specific user
- `to:username` - Tweets to specific user
- `#hashtag` - Tweets with hashtag
- `"exact phrase"` - Exact phrase match
- `lang:en` - Language filter
- `has:media` - Tweets with media

### 6. Get User Information
**Endpoint**: `GET /users/by/username/{username}`

**Response**:
```json
{
  "data": {
    "id": "987654321",
    "name": "Display Name",
    "username": "username",
    "verified": true,
    "public_metrics": {
      "followers_count": 1000,
      "following_count": 500,
      "tweet_count": 2000,
      "listed_count": 50
    }
  }
}
```

## Rate Limits
- **Tweet Creation**: 300 tweets per 15-minute window
- **Tweet Deletion**: 300 deletes per 15-minute window
- **Tweet Lookup**: 300 requests per 15-minute window
- **User Lookup**: 300 requests per 15-minute window

## Error Codes
- `400`: Bad Request - Invalid parameters
- `401`: Unauthorized - Invalid credentials
- `403`: Forbidden - Access denied
- `404`: Not Found - Resource doesn't exist
- `429`: Too Many Requests - Rate limit exceeded
- `500`: Internal Server Error

## Media Upload
**Endpoint**: `https://upload.twitter.com/1.1/media/upload.json`

**Process**:
1. Upload media file
2. Get media_id from response
3. Include media_id in tweet creation

## Webhooks
- **Account Activity API**: Real-time events
- **Filtered Stream**: Real-time tweet filtering
- **Sample Stream**: Random sample of tweets

## Best Practices
1. Use pagination for large datasets
2. Implement exponential backoff for rate limits
3. Cache user data to reduce API calls
4. Use appropriate tweet.fields to minimize data transfer
5. Monitor API usage in developer dashboard

## SDKs and Libraries
- **Python**: tweepy, python-twitter
- **Node.js**: twitter-api-v2, twit
- **Ruby**: twitter gem
- **Java**: Twitter4J
- **PHP**: TwitterOAuth

## Useful Resources
- Developer Portal: https://developer.twitter.com/
- API Reference: https://developer.twitter.com/en/docs/api-reference-index
- Postman Collection: Available in developer portal
- Rate Limit Dashboard: Monitor usage in real-time
