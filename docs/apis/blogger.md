# Blogger API Documentation

## Overview
Google Blogger API v3 allows developers to create, read, update, and delete blog posts and manage Blogger blogs programmatically. It uses OAuth 2.0 for authentication and integrates with Google's ecosystem.

## Authentication
- **OAuth 2.0**: Required for most operations
- **API Key**: For public read-only operations
- **Service Account**: For server-to-server applications
- **Google Cloud Project**: Required for API access

## Base URL
```
https://www.googleapis.com/blogger/v3/
```

## Authentication Setup

### 1. Google Cloud Project Setup
1. Go to https://console.cloud.google.com/
2. Create new project or select existing
3. Enable Blogger API v3
4. Create credentials (OAuth 2.0 or API Key)
5. Configure OAuth consent screen

### 2. OAuth 2.0 Flow
**Authorization URL**:
```
https://accounts.google.com/o/oauth2/auth?client_id={client_id}&redirect_uri={redirect_uri}&scope={scopes}&response_type=code&access_type=offline
```

**Token Exchange**:
```
POST https://oauth2.googleapis.com/token
Content-Type: application/x-www-form-urlencoded

code={auth_code}&client_id={client_id}&client_secret={client_secret}&grant_type=authorization_code&redirect_uri={redirect_uri}
```

## Required Scopes
- `https://www.googleapis.com/auth/blogger`: Full access
- `https://www.googleapis.com/auth/blogger.readonly`: Read-only access

## Core Operations

### 1. Get Blog Information
**Endpoint**: `GET /blogs/{blogId}`

**Headers**:
```
Authorization: Bearer {access_token}
```

**Response**:
```json
{
  "kind": "blogger#blog",
  "id": "blog_id_here",
  "name": "My Blog",
  "description": "This is my awesome blog",
  "published": "2024-01-01T12:00:00-08:00",
  "updated": "2024-01-01T12:00:00-08:00",
  "url": "https://myblog.blogspot.com/",
  "posts": {
    "totalItems": 42,
    "selfLink": "https://www.googleapis.com/blogger/v3/blogs/blog_id/posts"
  },
  "pages": {
    "totalItems": 5,
    "selfLink": "https://www.googleapis.com/blogger/v3/blogs/blog_id/pages"
  },
  "locale": {
    "language": "en",
    "country": "US",
    "variant": ""
  }
}
```

### 2. Get User's Blogs
**Endpoint**: `GET /users/{userId}/blogs`

**Parameters**:
- `userId`: Use "self" for authenticated user
- `fetchUserInfo`: Include user information

### 3. Create Post
**Endpoint**: `POST /blogs/{blogId}/posts`

**Request Body**:
```json
{
  "title": "Amazing Blog Post Title",
  "content": "<p>This is the post content with <strong>HTML</strong> formatting.</p><p>You can include images, links, and other HTML elements.</p>",
  "labels": ["technology", "tutorial", "blogger"],
  "published": "2024-01-01T12:00:00-08:00"
}
```

**Response**:
```json
{
  "kind": "blogger#post",
  "id": "post_id_here",
  "blog": {
    "id": "blog_id_here"
  },
  "published": "2024-01-01T12:00:00-08:00",
  "updated": "2024-01-01T12:00:00-08:00",
  "url": "https://myblog.blogspot.com/2024/01/amazing-blog-post-title.html",
  "selfLink": "https://www.googleapis.com/blogger/v3/blogs/blog_id/posts/post_id",
  "title": "Amazing Blog Post Title",
  "content": "<p>This is the post content with <strong>HTML</strong> formatting.</p>",
  "author": {
    "id": "author_id",
    "displayName": "Author Name",
    "url": "https://www.blogger.com/profile/author_id",
    "image": {
      "url": "https://img1.blogblog.com/img/b16-rounded.gif"
    }
  },
  "replies": {
    "totalItems": "0",
    "selfLink": "https://www.googleapis.com/blogger/v3/blogs/blog_id/posts/post_id/comments"
  },
  "labels": ["technology", "tutorial", "blogger"],
  "etag": "etag_value"
}
```

### 4. Get Posts
**Endpoint**: `GET /blogs/{blogId}/posts`

**Parameters**:
- `maxResults`: Maximum posts to return (max 500)
- `pageToken`: Pagination token
- `startDate`: Start date (RFC 3339)
- `endDate`: End date (RFC 3339)
- `labels`: Filter by labels (comma-separated)
- `orderBy`: "published" or "updated"
- `status`: "draft" or "live"
- `fetchBodies`: Include post content
- `fetchImages`: Include image information

**Response**:
```json
{
  "kind": "blogger#postList",
  "nextPageToken": "next_page_token",
  "items": [
    {
      "kind": "blogger#post",
      "id": "post_id",
      "title": "Post Title",
      "content": "Post content...",
      "published": "2024-01-01T12:00:00-08:00",
      "url": "https://myblog.blogspot.com/2024/01/post-title.html",
      "labels": ["label1", "label2"]
    }
  ]
}
```

### 5. Get Single Post
**Endpoint**: `GET /blogs/{blogId}/posts/{postId}`

### 6. Update Post
**Endpoint**: `PUT /blogs/{blogId}/posts/{postId}`

**Request Body**:
```json
{
  "title": "Updated Post Title",
  "content": "<p>Updated post content.</p>",
  "labels": ["updated", "technology"]
}
```

### 7. Delete Post
**Endpoint**: `DELETE /blogs/{blogId}/posts/{postId}`

**Response**: 200 OK with empty body on success

### 8. Search Posts
**Endpoint**: `GET /blogs/{blogId}/posts/search`

**Parameters**:
- `q`: Search query
- `fetchBodies`: Include post content
- `orderBy`: "published" or "updated"

## Draft Posts

### 1. Create Draft
**Endpoint**: `POST /blogs/{blogId}/posts`

**Request Body**:
```json
{
  "title": "Draft Post Title",
  "content": "<p>Draft content that's not published yet.</p>",
  "labels": ["draft", "work-in-progress"],
  "isDraft": true
}
```

### 2. Publish Draft
**Endpoint**: `POST /blogs/{blogId}/posts/{postId}/publish`

### 3. Revert to Draft
**Endpoint**: `POST /blogs/{blogId}/posts/{postId}/revert`

## Pages

### 1. Get Pages
**Endpoint**: `GET /blogs/{blogId}/pages`

### 2. Create Page
**Endpoint**: `POST /blogs/{blogId}/pages`

**Request Body**:
```json
{
  "title": "About Us",
  "content": "<p>This is our about page content.</p>"
}
```

### 3. Update/Delete Pages
Similar to posts: `PUT /blogs/{blogId}/pages/{pageId}`, `DELETE /blogs/{blogId}/pages/{pageId}`

## Comments

### 1. Get Comments
**Endpoint**: `GET /blogs/{blogId}/posts/{postId}/comments`

**Parameters**:
- `maxResults`: Maximum comments (max 500)
- `pageToken`: Pagination token
- `startDate`: Start date filter
- `endDate`: End date filter
- `status`: "emptied", "pending", or "live"

### 2. Get Single Comment
**Endpoint**: `GET /blogs/{blogId}/posts/{postId}/comments/{commentId}`

### 3. Delete Comment
**Endpoint**: `DELETE /blogs/{blogId}/posts/{postId}/comments/{commentId}`

### 4. Mark Comment as Spam
**Endpoint**: `POST /blogs/{blogId}/posts/{postId}/comments/{commentId}/spam`

### 5. Approve Comment
**Endpoint**: `POST /blogs/{blogId}/posts/{postId}/comments/{commentId}/approve`

## Users

### 1. Get User Profile
**Endpoint**: `GET /users/{userId}`

**Parameters**:
- `userId`: Use "self" for authenticated user

**Response**:
```json
{
  "kind": "blogger#user",
  "id": "user_id_here",
  "created": "2024-01-01T12:00:00-08:00",
  "url": "https://www.blogger.com/profile/user_id",
  "displayName": "User Display Name",
  "about": "User bio/about information",
  "locale": {
    "language": "en",
    "country": "US"
  },
  "blogs": {
    "selfLink": "https://www.googleapis.com/blogger/v3/users/user_id/blogs"
  }
}
```

## Blog Settings and Management

### 1. Get Blog by URL
**Endpoint**: `GET /blogs/byurl`

**Parameters**:
- `url`: Blog URL (e.g., "https://myblog.blogspot.com")

### 2. Blog Statistics
Available through the blog resource:
- Total posts count
- Total pages count
- Last updated timestamp
- Publication date

## Content Formatting
Blogger supports:
- **HTML**: Full HTML markup
- **Rich Text**: Through Blogger editor
- **Images**: Hosted on Google's servers
- **Videos**: YouTube integration
- **Gadgets**: Blogger widgets and gadgets

## Image Handling
- **Upload**: Images uploaded through web interface
- **Hosting**: Google hosts images automatically
- **Formats**: JPEG, PNG, GIF supported
- **Size Limits**: Reasonable file size limits apply

## Rate Limits and Quotas
- **Daily Quota**: 10,000 requests per day (default)
- **Per-user Rate Limit**: 100 requests per 100 seconds per user
- **Batch Requests**: Up to 1000 operations per batch
- **Quota Increase**: Available through Google Cloud Console

## Error Handling
**Error Response Format**:
```json
{
  "error": {
    "errors": [
      {
        "domain": "global",
        "reason": "notFound",
        "message": "Not Found"
      }
    ],
    "code": 404,
    "message": "Not Found"
  }
}
```

**Common Error Codes**:
- `400`: Bad Request - Invalid parameters
- `401`: Unauthorized - Invalid credentials
- `403`: Forbidden - Insufficient permissions
- `404`: Not Found - Resource doesn't exist
- `409`: Conflict - Resource conflict

## Best Practices
1. **Authentication**: Use OAuth 2.0 for user operations
2. **Pagination**: Handle large result sets properly
3. **Caching**: Cache blog and user information
4. **Error Handling**: Implement retry logic with exponential backoff
5. **Content**: Use proper HTML formatting
6. **Labels**: Use consistent labeling for organization
7. **Scheduling**: Use published date for scheduling
8. **Backup**: Regular backup of content

## Content Guidelines
- Follow Blogger's Content Policy
- Use appropriate HTML formatting
- Include relevant labels/tags
- Write descriptive titles
- Optimize for search engines
- Engage with comments appropriately

## SEO Optimization
- **Titles**: Descriptive, keyword-rich titles
- **Content**: Quality, original content
- **Labels**: Relevant tags and categories
- **URLs**: Clean, descriptive URLs
- **Meta Tags**: Blogger handles basic meta tags
- **Sitemaps**: Automatically generated

## Blogger Features
- **Custom Domains**: Use your own domain
- **Templates**: Customizable blog themes
- **Gadgets**: Widgets and add-ons
- **AdSense Integration**: Monetization options
- **Analytics**: Google Analytics integration
- **Comments**: Built-in comment system

## Migration and Export
- **Export**: XML export of all blog data
- **Import**: Import from other platforms
- **Backup**: Regular data backups
- **Domain Migration**: Move to custom domains

## SDKs and Libraries
- **Python**: google-api-python-client
- **JavaScript**: googleapis (Node.js)
- **Java**: google-api-java-client
- **PHP**: google-api-php-client
- **C#**: Google.Apis.Blogger.v3
- **Ruby**: google-api-client

## Useful Resources
- Blogger API Documentation: https://developers.google.com/blogger/
- Google Cloud Console: https://console.cloud.google.com/
- Blogger Help Center: https://support.google.com/blogger/
- Content Policy: https://www.blogger.com/content-policy.g
- Developer Console: https://console.developers.google.com/
