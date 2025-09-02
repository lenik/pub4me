# Medium API Documentation

## Overview
Medium's API allows developers to programmatically create posts, manage publications, and retrieve user information. The API is RESTful and uses OAuth2 for authentication.

## Authentication
- **Integration Token**: Self-issued token for personal use
- **OAuth2**: For third-party applications
- **Bearer Token**: Used in Authorization header

## Base URL
```
https://api.medium.com/v1/
```

## Core Operations

### 1. Get Current User
**Endpoint**: `GET /me`

**Headers**:
```
Authorization: Bearer {integration_token}
Content-Type: application/json
```

**Response**:
```json
{
  "data": {
    "id": "5303d74c64f66366f00cb9b2a94f3251bf5",
    "username": "majelbstoat",
    "name": "Jamie Talbot",
    "url": "https://medium.com/@majelbstoat",
    "imageUrl": "https://images.medium.com/0*fkfQiTzT7TlUGGyI.png"
  }
}
```

### 2. Create Post
**Endpoint**: `POST /users/{userId}/posts`

**Headers**:
```
Authorization: Bearer {integration_token}
Content-Type: application/json
```

**Request Body**:
```json
{
  "title": "Liverpool FC",
  "contentFormat": "html",
  "content": "<h1>Liverpool FC</h1><p>You'll never walk alone.</p>",
  "canonicalUrl": "http://jamietalbot.com/posts/liverpool-fc",
  "tags": ["football", "sport", "Liverpool"],
  "publishStatus": "public",
  "license": "all-rights-reserved",
  "notifyFollowers": false
}
```

**Parameters**:
- `title` (required): The title of the post
- `contentFormat` (required): "html" or "markdown"
- `content` (required): The body of the post
- `tags` (optional): Array of tags (max 3, max 25 chars each)
- `publishStatus` (optional): "public", "draft", or "unlisted"
- `license` (optional): License type
- `canonicalUrl` (optional): Original URL if republishing
- `notifyFollowers` (optional): Boolean to notify followers

**Response**:
```json
{
  "data": {
    "id": "e6f36a",
    "title": "Liverpool FC",
    "authorId": "5303d74c64f66366f00cb9b2a94f3251bf5",
    "tags": ["football", "sport", "Liverpool"],
    "url": "https://medium.com/@majelbstoat/liverpool-fc-e6f36a",
    "canonicalUrl": "http://jamietalbot.com/posts/liverpool-fc",
    "publishStatus": "public",
    "publishedAt": 1442286338435,
    "license": "all-rights-reserved",
    "licenseUrl": "https://medium.com/policy/9db0094a1e0f"
  }
}
```

### 3. Get User's Publications
**Endpoint**: `GET /users/{userId}/publications`

**Response**:
```json
{
  "data": [
    {
      "id": "b969ac62a46b",
      "name": "About Medium",
      "description": "What is this thing and how does it work?",
      "url": "https://medium.com/about",
      "imageUrl": "https://cdn-images-1.medium.com/fit/c/200/200/0*ae1jbP_od0W6EulE.jpeg"
    }
  ]
}
```

### 4. Create Post in Publication
**Endpoint**: `POST /publications/{publicationId}/posts`

**Request Body**: Same as creating a user post

### 5. Get Publication Contributors
**Endpoint**: `GET /publications/{publicationId}/contributors`

**Response**:
```json
{
  "data": [
    {
      "publicationId": "b969ac62a46b",
      "userId": "13a06af6b17066627f14",
      "role": "editor"
    }
  ]
}
```

## Content Formats

### HTML Format
```json
{
  "contentFormat": "html",
  "content": "<h1>Title</h1><p>Content with <strong>formatting</strong></p>"
}
```

### Markdown Format
```json
{
  "contentFormat": "markdown",
  "content": "# Title\n\nContent with **formatting**"
}
```

## Publish Status Options
- `public`: Visible to everyone, appears in user's profile
- `draft`: Only visible to author, not published
- `unlisted`: Visible via direct link, doesn't appear in profile

## License Types
- `all-rights-reserved`: Default copyright
- `cc-40-by`: Creative Commons Attribution
- `cc-40-by-sa`: Creative Commons Attribution-ShareAlike
- `cc-40-by-nd`: Creative Commons Attribution-NoDerivs
- `cc-40-by-nc`: Creative Commons Attribution-NonCommercial
- `cc-40-by-nc-nd`: Creative Commons Attribution-NonCommercial-NoDerivs
- `cc-40-by-nc-sa`: Creative Commons Attribution-NonCommercial-ShareAlike
- `cc-40-zero`: Creative Commons Zero
- `public-domain`: Public Domain

## Rate Limits
- **Posts**: 1000 posts per hour per user
- **API Calls**: 1000 requests per hour per integration token

## Error Codes
- `400`: Bad Request - Invalid parameters
- `401`: Unauthorized - Invalid token
- `403`: Forbidden - Access denied
- `404`: Not Found - Resource doesn't exist
- `429`: Too Many Requests - Rate limit exceeded
- `500`: Internal Server Error

## Error Response Format
```json
{
  "errors": [
    {
      "message": "The request was invalid.",
      "code": 400
    }
  ]
}
```

## Authentication Setup

### Integration Token (Recommended for personal use)
1. Go to Medium Settings
2. Navigate to "Integration tokens"
3. Generate new token
4. Use in Authorization header: `Bearer {token}`

### OAuth2 Flow
1. Register application at https://medium.com/me/applications
2. Get client_id and client_secret
3. Redirect user to authorization URL
4. Exchange authorization code for access token

## Best Practices
1. Use integration tokens for personal automation
2. Cache user and publication data
3. Validate content before posting
4. Handle rate limits gracefully
5. Use appropriate content format (HTML vs Markdown)
6. Keep titles under 100 characters
7. Use relevant tags (max 3)
8. Set canonical URLs for republished content

## Limitations
- No API for deleting posts
- No API for editing existing posts
- No API for retrieving post analytics
- Limited to 3 tags per post
- No API for managing followers/following
- No API for retrieving post comments

## SDKs and Libraries
- **Python**: medium-api, python-medium
- **Node.js**: medium-sdk, medium-api
- **Ruby**: medium-api-ruby
- **PHP**: medium-api-php

## Useful Resources
- Official Documentation: https://github.com/Medium/medium-api-docs
- Developer Applications: https://medium.com/me/applications
- Medium Partner Program: For monetization features
- Medium Publications: For collaborative publishing
