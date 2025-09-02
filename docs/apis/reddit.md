# Reddit API Documentation

## Overview
Reddit's API allows developers to interact with Reddit programmatically. It supports OAuth2 authentication and provides endpoints for posting, commenting, voting, and retrieving content.

## Authentication
- **OAuth2**: Required for most operations
- **Client Credentials**: App-only authentication
- **User Agent**: Required header for all requests
- **Rate Limiting**: 60 requests per minute per OAuth client

## Base URL
```
https://oauth.reddit.com/
```

## Authentication Setup

### 1. Register Application
1. Go to https://www.reddit.com/prefs/apps
2. Click "Create App" or "Create Another App"
3. Choose app type:
   - **script**: Personal use scripts
   - **web app**: Web applications
   - **installed app**: Mobile/desktop apps

### 2. OAuth2 Flow
**Token Endpoint**: `POST https://www.reddit.com/api/v1/access_token`

**Headers**:
```
Authorization: Basic {base64(client_id:client_secret)}
User-Agent: YourApp/1.0 by YourUsername
```

**Request Body** (for script apps):
```
grant_type=password&username={username}&password={password}
```

**Response**:
```json
{
  "access_token": "bearer_token_here",
  "token_type": "bearer",
  "expires_in": 3600,
  "scope": "identity edit flair history modconfig modflair modlog modposts modwiki mysubreddits privatemessages read report save submit subscribe vote wikiedit wikiread"
}
```

## Core Operations

### 1. Submit Post
**Endpoint**: `POST /api/submit`

**Headers**:
```
Authorization: Bearer {access_token}
User-Agent: YourApp/1.0 by YourUsername
Content-Type: application/x-www-form-urlencoded
```

**Request Body**:
```
sr=subreddit_name&kind=self&title=Post Title&text=Post content here&api_type=json
```

**Parameters**:
- `sr`: Subreddit name (without r/)
- `kind`: "self" (text), "link" (URL), "image", "video"
- `title`: Post title (required)
- `text`: Text content (for self posts)
- `url`: URL (for link posts)
- `api_type`: "json" for JSON response

**Response**:
```json
{
  "json": {
    "errors": [],
    "data": {
      "url": "https://www.reddit.com/r/test/comments/abc123/post_title/",
      "drafts_count": 0,
      "id": "abc123",
      "name": "t3_abc123"
    }
  }
}
```

### 2. Submit Comment
**Endpoint**: `POST /api/comment`

**Request Body**:
```
thing_id=t3_abc123&text=Comment text here&api_type=json
```

**Parameters**:
- `thing_id`: Full ID of post (t3_) or comment (t1_) being replied to
- `text`: Comment content
- `api_type`: "json"

### 3. Delete Post/Comment
**Endpoint**: `POST /api/del`

**Request Body**:
```
id=t3_abc123&api_type=json
```

### 4. Edit Post/Comment
**Endpoint**: `POST /api/editusertext`

**Request Body**:
```
thing_id=t3_abc123&text=Updated content&api_type=json
```

### 5. Vote on Post/Comment
**Endpoint**: `POST /api/vote`

**Request Body**:
```
id=t3_abc123&dir=1&api_type=json
```

**Parameters**:
- `id`: Full ID of item to vote on
- `dir`: Vote direction (1=upvote, 0=no vote, -1=downvote)

### 6. Get Post Details
**Endpoint**: `GET /r/{subreddit}/comments/{post_id}`

**Response**: Returns post and comments in JSON format

### 7. Get Subreddit Posts
**Endpoint**: `GET /r/{subreddit}/{sort}`

**Parameters**:
- `sort`: "hot", "new", "rising", "top"
- `limit`: Number of posts (max 100)
- `after`: Pagination token
- `t`: Time period for "top" sort ("hour", "day", "week", "month", "year", "all")

**Response**:
```json
{
  "kind": "Listing",
  "data": {
    "after": "t3_xyz789",
    "dist": 25,
    "children": [
      {
        "kind": "t3",
        "data": {
          "id": "abc123",
          "title": "Post Title",
          "selftext": "Post content",
          "author": "username",
          "score": 42,
          "num_comments": 5,
          "created_utc": 1640995200,
          "subreddit": "test",
          "permalink": "/r/test/comments/abc123/post_title/"
        }
      }
    ]
  }
}
```

### 8. Get User Profile
**Endpoint**: `GET /user/{username}/about`

### 9. Get User Posts
**Endpoint**: `GET /user/{username}/submitted`

### 10. Get User Comments
**Endpoint**: `GET /user/{username}/comments`

### 11. Search Reddit
**Endpoint**: `GET /search`

**Parameters**:
- `q`: Search query
- `sort`: "relevance", "hot", "top", "new", "comments"
- `t`: Time period
- `type`: "sr", "link", "user" (default: all)
- `restrict_sr`: Boolean to limit to specific subreddit

## Content Types (Thing Types)
- `t1`: Comment
- `t2`: Account/User
- `t3`: Link/Post
- `t4`: Message
- `t5`: Subreddit
- `t6`: Award

## Subreddit Operations

### 1. Get Subreddit Info
**Endpoint**: `GET /r/{subreddit}/about`

### 2. Subscribe to Subreddit
**Endpoint**: `POST /api/subscribe`

**Request Body**:
```
action=sub&sr_name=subreddit_name&api_type=json
```

### 3. Get Subreddit Rules
**Endpoint**: `GET /r/{subreddit}/about/rules`

### 4. Get Moderators
**Endpoint**: `GET /r/{subreddit}/about/moderators`

## Rate Limits and Best Practices
- **Rate Limit**: 60 requests per minute per OAuth client
- **User-Agent**: Must be unique and descriptive
- **Respect**: Follow subreddit rules and Reddit's content policy
- **Caching**: Cache responses to reduce API calls
- **Error Handling**: Handle rate limits with exponential backoff

## Error Handling
**Common Error Response**:
```json
{
  "json": {
    "errors": [
      ["RATELIMIT", "you are doing that too much. try again in 5 minutes.", "ratelimit"]
    ]
  }
}
```

**Common Error Types**:
- `RATELIMIT`: Rate limit exceeded
- `USER_REQUIRED`: Authentication required
- `SUBREDDIT_REQUIRED`: Invalid subreddit
- `NO_TEXT`: Missing required text
- `TOO_LONG`: Content exceeds length limit

## Moderation API

### 1. Approve Post/Comment
**Endpoint**: `POST /api/approve`

### 2. Remove Post/Comment
**Endpoint**: `POST /api/remove`

### 3. Ban User
**Endpoint**: `POST /r/{subreddit}/api/friend`

### 4. Get Moderation Queue
**Endpoint**: `GET /r/{subreddit}/about/modqueue`

### 5. Get Reports
**Endpoint**: `GET /r/{subreddit}/about/reports`

## Media Upload

### 1. Upload Image
**Endpoint**: `POST https://reddit-uploaded-media.s3-accelerate.amazonaws.com/`

Process:
1. Get upload lease: `POST /api/media/asset.json`
2. Upload to S3 using lease
3. Use media URL in post submission

## Webhook Events
Reddit doesn't provide webhooks, but you can:
- Poll for new posts/comments
- Use Reddit's real-time features where available
- Monitor specific users/subreddits

## SDKs and Libraries
- **Python**: PRAW (Python Reddit API Wrapper)
- **JavaScript**: snoowrap, reddit-api-client
- **Java**: JRAW (Java Reddit API Wrapper)
- **C#**: Reddit.NET
- **Ruby**: redd, snoo
- **Go**: go-reddit

## PRAW Example (Python)
```python
import praw

reddit = praw.Reddit(
    client_id="your_client_id",
    client_secret="your_client_secret",
    username="your_username",
    password="your_password",
    user_agent="YourApp/1.0 by YourUsername"
)

# Submit post
subreddit = reddit.subreddit("test")
subreddit.submit("Post Title", selftext="Post content")

# Get hot posts
for submission in subreddit.hot(limit=10):
    print(submission.title)
```

## Useful Resources
- Official API Documentation: https://www.reddit.com/dev/api/
- PRAW Documentation: https://praw.readthedocs.io/
- Reddit Apps: https://www.reddit.com/prefs/apps
- Content Policy: https://www.redditinc.com/policies/content-policy
- API Terms: https://www.reddit.com/wiki/api-terms
- Developer Subreddit: r/redditdev
