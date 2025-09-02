# Tistory API Documentation

## Overview
Tistory is a popular Korean blogging platform owned by Kakao. It provides APIs for blog management, posting, and content operations.

## Authentication
- **OAuth 2.0**: Required for all operations
- **Client ID/Secret**: Application credentials from Kakao Developers
- **Access Token**: User authorization token
- **Refresh Token**: Token refresh capability

## Base URL
```
https://www.tistory.com/apis
```

## Authentication Setup

### 1. Register Application
1. Go to https://developers.kakao.com/
2. Create new application
3. Enable Tistory API
4. Get Client ID and Client Secret
5. Configure redirect URIs

### 2. OAuth 2.0 Flow
**Authorization URL**:
```
https://www.tistory.com/oauth/authorize?client_id={client_id}&redirect_uri={redirect_uri}&response_type=code&state={state}
```

**Token Exchange**:
```
POST https://www.tistory.com/oauth/access_token
Content-Type: application/x-www-form-urlencoded

client_id={client_id}&client_secret={client_secret}&redirect_uri={redirect_uri}&code={auth_code}&grant_type=authorization_code
```

**Response**:
```
access_token=ACCESS_TOKEN&state=STATE
```

## Core Operations

### 1. Get Blog Information
**Endpoint**: `GET /blog/info`

**Parameters**:
- `access_token`: Access token (required)
- `output`: Response format (json, xml) - default: xml

**Request**:
```bash
curl "https://www.tistory.com/apis/blog/info?access_token=ACCESS_TOKEN&output=json"
```

**Response**:
```json
{
  "tistory": {
    "status": "200",
    "item": {
      "id": "blogname",
      "title": "Blog Title",
      "description": "Blog description",
      "default": "Y",
      "blogIconUrl": "https://t1.daumcdn.net/tistory_admin/static/manage/images/r3/default_L.png",
      "faviconUrl": "https://t1.daumcdn.net/tistory_admin/static/manage/images/favicon/favicon-16x16.png",
      "profileThumbnailImageUrl": "https://img1.daumcdn.net/thumb/C58x58/?fname=profile.jpg",
      "profileImageUrl": "https://img1.daumcdn.net/thumb/C160x160/?fname=profile.jpg",
      "secondaryUrl": "",
      "statistics": {
        "post": "42",
        "comment": "156",
        "trackback": "0",
        "guestbook": "0",
        "invitation": "0"
      }
    }
  }
}
```

### 2. Get Post List
**Endpoint**: `GET /post/list`

**Parameters**:
- `access_token`: Access token (required)
- `output`: Response format (json, xml)
- `blogName`: Blog name (required)
- `page`: Page number (default: 1)
- `count`: Posts per page (default: 10, max: 30)
- `categoryId`: Category ID filter
- `sort`: Sort order (id, date) - default: id

**Request**:
```bash
curl "https://www.tistory.com/apis/post/list?access_token=ACCESS_TOKEN&output=json&blogName=BLOG_NAME"
```

**Response**:
```json
{
  "tistory": {
    "status": "200",
    "item": {
      "url": "https://blogname.tistory.com",
      "secondaryUrl": "",
      "page": "1",
      "count": "10",
      "totalCount": "42",
      "posts": {
        "post": [
          {
            "id": "123",
            "title": "Post Title",
            "postUrl": "https://blogname.tistory.com/123",
            "visibility": "20",
            "categoryId": "456789",
            "comments": "5",
            "trackbacks": "0",
            "date": "1640995200"
          }
        ]
      }
    }
  }
}
```

### 3. Write Post
**Endpoint**: `POST /post/write`

**Parameters**:
- `access_token`: Access token (required)
- `output`: Response format (json, xml)
- `blogName`: Blog name (required)
- `title`: Post title (required)
- `content`: Post content (HTML allowed)
- `visibility`: Visibility (0=private, 3=protected, 20=public) - default: 20
- `category`: Category ID
- `published`: Publish date (timestamp)
- `slogan`: Post slogan/excerpt
- `tag`: Tags (comma-separated)
- `acceptComment`: Allow comments (0=no, 1=yes) - default: 1
- `password`: Password for protected posts

**Request**:
```bash
curl -X POST "https://www.tistory.com/apis/post/write" \
  -d "access_token=ACCESS_TOKEN" \
  -d "output=json" \
  -d "blogName=BLOG_NAME" \
  -d "title=My New Post" \
  -d "content=<p>This is my blog post content.</p>" \
  -d "visibility=20" \
  -d "tag=blogging,tistory"
```

**Response**:
```json
{
  "tistory": {
    "status": "200",
    "postId": "123",
    "url": "https://blogname.tistory.com/123"
  }
}
```

### 4. Read Post
**Endpoint**: `GET /post/read`

**Parameters**:
- `access_token`: Access token (required)
- `output`: Response format (json, xml)
- `blogName`: Blog name (required)
- `postId`: Post ID (required)

**Response**:
```json
{
  "tistory": {
    "status": "200",
    "item": {
      "url": "https://blogname.tistory.com",
      "secondaryUrl": "",
      "post": {
        "id": "123",
        "title": "Post Title",
        "content": "<p>Post content here...</p>",
        "categoryId": "456789",
        "postUrl": "https://blogname.tistory.com/123",
        "visibility": "20",
        "acceptComment": "1",
        "tags": {
          "tag": ["tag1", "tag2", "tag3"]
        },
        "comments": "5",
        "trackbacks": "0",
        "date": "1640995200"
      }
    }
  }
}
```

### 5. Modify Post
**Endpoint**: `POST /post/modify`

**Parameters**:
- `access_token`: Access token (required)
- `output`: Response format (json, xml)
- `blogName`: Blog name (required)
- `postId`: Post ID (required)
- `title`: Post title
- `content`: Post content
- `visibility`: Visibility level
- `category`: Category ID
- `published`: Publish date
- `slogan`: Post slogan
- `tag`: Tags
- `acceptComment`: Allow comments
- `password`: Password for protected posts

### 6. Get Categories
**Endpoint**: `GET /category/list`

**Parameters**:
- `access_token`: Access token (required)
- `output`: Response format (json, xml)
- `blogName`: Blog name (required)

**Response**:
```json
{
  "tistory": {
    "status": "200",
    "item": {
      "url": "https://blogname.tistory.com",
      "secondaryUrl": "",
      "categories": {
        "category": [
          {
            "id": "456789",
            "name": "Technology",
            "parent": "",
            "label": "Technology",
            "entries": "15"
          },
          {
            "id": "456790",
            "name": "Programming",
            "parent": "456789",
            "label": "Technology/Programming",
            "entries": "8"
          }
        ]
      }
    }
  }
}
```

### 7. Get Recent Comments
**Endpoint**: `GET /comment/newest`

**Parameters**:
- `access_token`: Access token (required)
- `output`: Response format (json, xml)
- `blogName`: Blog name (required)
- `page`: Page number (default: 1)
- `count`: Comments per page (default: 10, max: 10)

### 8. Get Recent Comments for Post
**Endpoint**: `GET /comment/list`

**Parameters**:
- `access_token`: Access token (required)
- `output`: Response format (json, xml)
- `blogName`: Blog name (required)
- `postId`: Post ID (required)

## File Upload

### 1. Upload Attachment
**Endpoint**: `POST /post/attach`

**Parameters**:
- `access_token`: Access token (required)
- `output`: Response format (json, xml)
- `blogName`: Blog name (required)
- `uploadedfile`: File to upload (multipart/form-data)

**Response**:
```json
{
  "tistory": {
    "status": "200",
    "url": "https://img1.daumcdn.net/thumb/R1280x0/?scode=mtistory2&fname=uploaded_file.jpg",
    "replacer": "##_1N_##"
  }
}
```

## Error Handling
**Error Response Format**:
```json
{
  "tistory": {
    "status": "400",
    "error_message": "Bad Request"
  }
}
```

**Common Status Codes**:
- `200`: Success
- `400`: Bad Request - Invalid parameters
- `401`: Unauthorized - Invalid access token
- `403`: Forbidden - Access denied
- `404`: Not Found - Blog or post not found
- `500`: Internal Server Error

## Rate Limits
- **Hourly Limits**: Varies by operation type
- **Daily Limits**: Overall daily quotas
- **Per-blog Limits**: Limits per blog
- **File Upload**: Size and type restrictions

## Content Guidelines
- **Korean Language**: Primarily Korean content platform
- **HTML Support**: Rich HTML content supported
- **Image Optimization**: Optimize images for web
- **SEO**: Use appropriate titles and tags
- **Categories**: Organize content with categories
- **Tags**: Use relevant tags for discoverability

## Best Practices
1. **Content Quality**: Focus on high-quality, engaging content
2. **Regular Posting**: Maintain consistent posting schedule
3. **Image Optimization**: Compress images for faster loading
4. **SEO Optimization**: Use keywords in titles and content
5. **Category Organization**: Use logical category structure
6. **Tag Strategy**: Use relevant, searchable tags
7. **Mobile Optimization**: Ensure content works on mobile
8. **Community Engagement**: Respond to comments

## Visibility Levels
- `0`: Private (비공개)
- `3`: Protected (보호) - Password required
- `15`: Tistory users only (티스토리 회원만)
- `20`: Public (공개)

## File Upload Restrictions
- **Image Formats**: JPG, PNG, GIF, BMP
- **File Size**: Maximum 10MB per file
- **Total Storage**: Varies by account type
- **Batch Upload**: Multiple files supported

## Useful Resources
- Kakao Developers: https://developers.kakao.com/
- Tistory API Guide: https://tistory.github.io/document-tistory-apis/
- Tistory Help: https://help.tistory.com/
- Developer Community: Kakao developer forums
