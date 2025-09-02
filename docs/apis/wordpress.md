# WordPress REST API Documentation

## Overview
WordPress REST API provides endpoints for interacting with WordPress sites programmatically. It supports creating, reading, updating, and deleting posts, pages, users, and other WordPress content types.

## Authentication
- **Application Passwords**: Recommended for external applications
- **OAuth 1.0a**: For third-party applications
- **Basic Authentication**: Username/password (plugin required)
- **JWT Authentication**: JSON Web Tokens (plugin required)
- **Cookie Authentication**: For same-domain requests

## Base URL
```
Self-hosted: https://yoursite.com/wp-json/wp/v2/
WordPress.com: https://public-api.wordpress.com/wp/v2/sites/{site_id}/
```

## Authentication Methods

### 1. Application Passwords (Recommended)
1. Go to WordPress Admin → Users → Profile
2. Scroll to "Application Passwords"
3. Generate new password for your app
4. Use with Basic Auth: `username:app_password`

### 2. WordPress.com OAuth
**Authorization URL**:
```
https://public-api.wordpress.com/oauth2/authorize?client_id={client_id}&redirect_uri={redirect_uri}&response_type=code&scope={scopes}
```

**Token Exchange**:
```
POST https://public-api.wordpress.com/oauth2/token
Content-Type: application/x-www-form-urlencoded

client_id={client_id}&client_secret={client_secret}&code={code}&grant_type=authorization_code&redirect_uri={redirect_uri}
```

## Core Operations

### 1. Create Post
**Endpoint**: `POST /posts`

**Headers**:
```
Authorization: Bearer {access_token}
Content-Type: application/json
```

**Request Body**:
```json
{
  "title": "Amazing Blog Post Title",
  "content": "<p>This is the post content with <strong>HTML</strong> formatting.</p>",
  "excerpt": "Brief description of the post",
  "status": "publish",
  "author": 1,
  "featured_media": 123,
  "categories": [1, 5],
  "tags": [10, 15, 20],
  "meta": {
    "custom_field": "custom_value"
  },
  "date": "2024-01-01T12:00:00",
  "slug": "amazing-blog-post-title"
}
```

**Status Options**:
- `publish`: Published and visible
- `draft`: Draft (not published)
- `pending`: Pending review
- `private`: Private (only visible to author)
- `future`: Scheduled for future publication

**Response**:
```json
{
  "id": 123,
  "date": "2024-01-01T12:00:00",
  "date_gmt": "2024-01-01T12:00:00",
  "guid": {
    "rendered": "https://yoursite.com/?p=123"
  },
  "modified": "2024-01-01T12:00:00",
  "modified_gmt": "2024-01-01T12:00:00",
  "slug": "amazing-blog-post-title",
  "status": "publish",
  "type": "post",
  "link": "https://yoursite.com/amazing-blog-post-title/",
  "title": {
    "rendered": "Amazing Blog Post Title"
  },
  "content": {
    "rendered": "<p>This is the post content with <strong>HTML</strong> formatting.</p>",
    "protected": false
  },
  "excerpt": {
    "rendered": "<p>Brief description of the post</p>",
    "protected": false
  },
  "author": 1,
  "featured_media": 123,
  "comment_status": "open",
  "ping_status": "open",
  "sticky": false,
  "template": "",
  "format": "standard",
  "categories": [1, 5],
  "tags": [10, 15, 20]
}
```

### 2. Get Posts
**Endpoint**: `GET /posts`

**Parameters**:
- `per_page`: Posts per page (max 100)
- `page`: Page number
- `search`: Search term
- `author`: Author ID
- `categories`: Category IDs (comma-separated)
- `tags`: Tag IDs (comma-separated)
- `status`: Post status
- `orderby`: date, relevance, id, include, title, slug
- `order`: asc, desc

**Response**:
```json
[
  {
    "id": 123,
    "title": {
      "rendered": "Post Title"
    },
    "content": {
      "rendered": "Post content..."
    },
    "excerpt": {
      "rendered": "Post excerpt..."
    },
    "date": "2024-01-01T12:00:00",
    "link": "https://yoursite.com/post-slug/",
    "author": 1,
    "categories": [1],
    "tags": [10, 15]
  }
]
```

### 3. Get Single Post
**Endpoint**: `GET /posts/{id}`

### 4. Update Post
**Endpoint**: `POST /posts/{id}` or `PUT /posts/{id}`

**Request Body**: Same as create post, only include fields to update

### 5. Delete Post
**Endpoint**: `DELETE /posts/{id}`

**Parameters**:
- `force`: true (permanently delete), false (move to trash)

**Response**:
```json
{
  "deleted": true,
  "previous": {
    "id": 123,
    "title": {
      "rendered": "Deleted Post Title"
    }
  }
}
```

## Pages

### 1. Create Page
**Endpoint**: `POST /pages`

**Request Body**:
```json
{
  "title": "About Us",
  "content": "<p>This is our about page content.</p>",
  "status": "publish",
  "parent": 0,
  "menu_order": 1,
  "template": "page-about.php"
}
```

### 2. Get Pages
**Endpoint**: `GET /pages`

### 3. Update/Delete Pages
Similar to posts: `POST /pages/{id}`, `DELETE /pages/{id}`

## Media

### 1. Upload Media
**Endpoint**: `POST /media`

**Headers**:
```
Authorization: Bearer {access_token}
Content-Type: multipart/form-data
Content-Disposition: attachment; filename="image.jpg"
```

**Request Body**: Binary file data

**Response**:
```json
{
  "id": 456,
  "date": "2024-01-01T12:00:00",
  "slug": "image",
  "type": "attachment",
  "link": "https://yoursite.com/image/",
  "title": {
    "rendered": "image"
  },
  "author": 1,
  "media_type": "image",
  "mime_type": "image/jpeg",
  "media_details": {
    "width": 1920,
    "height": 1080,
    "file": "2024/01/image.jpg",
    "sizes": {
      "thumbnail": {
        "file": "image-150x150.jpg",
        "width": 150,
        "height": 150,
        "mime_type": "image/jpeg",
        "source_url": "https://yoursite.com/wp-content/uploads/2024/01/image-150x150.jpg"
      }
    }
  },
  "source_url": "https://yoursite.com/wp-content/uploads/2024/01/image.jpg"
}
```

### 2. Get Media
**Endpoint**: `GET /media`

### 3. Update Media
**Endpoint**: `POST /media/{id}`

## Categories and Tags

### 1. Get Categories
**Endpoint**: `GET /categories`

### 2. Create Category
**Endpoint**: `POST /categories`

**Request Body**:
```json
{
  "name": "Technology",
  "description": "Posts about technology",
  "slug": "technology",
  "parent": 0
}
```

### 3. Get Tags
**Endpoint**: `GET /tags`

### 4. Create Tag
**Endpoint**: `POST /tags`

**Request Body**:
```json
{
  "name": "WordPress",
  "description": "WordPress related posts",
  "slug": "wordpress"
}
```

## Users

### 1. Get Users
**Endpoint**: `GET /users`

**Parameters**:
- `roles`: Filter by user roles
- `capabilities`: Filter by capabilities
- `who`: authors (users who can publish posts)

### 2. Get Current User
**Endpoint**: `GET /users/me`

### 3. Create User
**Endpoint**: `POST /users`

**Request Body**:
```json
{
  "username": "newuser",
  "email": "user@example.com",
  "password": "secure_password",
  "roles": ["author"],
  "first_name": "John",
  "last_name": "Doe",
  "description": "User bio"
}
```

## Comments

### 1. Get Comments
**Endpoint**: `GET /comments`

**Parameters**:
- `post`: Post ID
- `author_email`: Filter by author email
- `status`: approved, hold, spam, trash

### 2. Create Comment
**Endpoint**: `POST /comments`

**Request Body**:
```json
{
  "post": 123,
  "author_name": "John Doe",
  "author_email": "john@example.com",
  "content": "Great post! Thanks for sharing."
}
```

## Custom Post Types

### 1. Register Custom Post Type
In WordPress theme/plugin:
```php
register_post_type('product', array(
    'show_in_rest' => true,
    'rest_base' => 'products'
));
```

### 2. Access Custom Post Type
**Endpoint**: `GET /products` (based on rest_base)

## Custom Fields and Meta

### 1. Register Meta Fields
```php
register_meta('post', 'custom_field', array(
    'show_in_rest' => true,
    'type' => 'string',
    'single' => true
));
```

### 2. Include in API Response
Meta fields appear in the `meta` object when registered properly.

## WordPress.com Specific Features

### 1. Site Information
**Endpoint**: `GET /sites/{site_id}`

### 2. Site Stats
**Endpoint**: `GET /sites/{site_id}/stats`

### 3. Followers
**Endpoint**: `GET /sites/{site_id}/followers`

## Error Handling
**Error Response Format**:
```json
{
  "code": "rest_cannot_create",
  "message": "Sorry, you are not allowed to create posts as this user.",
  "data": {
    "status": 403
  }
}
```

**Common Error Codes**:
- `rest_forbidden`: Insufficient permissions
- `rest_invalid_param`: Invalid parameter value
- `rest_missing_callback_param`: Required parameter missing
- `rest_post_invalid_id`: Invalid post ID

## Rate Limits
- **Self-hosted**: No built-in limits (depends on server)
- **WordPress.com**: 
  - 1000 requests per hour per access token
  - 18000 requests per hour per IP address

## Best Practices
1. **Authentication**: Use Application Passwords for external apps
2. **Pagination**: Handle large datasets with pagination
3. **Caching**: Cache responses when appropriate
4. **Error Handling**: Implement proper error handling
5. **Validation**: Validate data before sending requests
6. **Permissions**: Check user capabilities
7. **Security**: Use HTTPS and secure authentication
8. **Performance**: Use specific fields parameter to reduce payload

## Content Formatting
WordPress supports various content formats:
- **HTML**: Full HTML markup
- **Markdown**: With plugin support
- **Gutenberg Blocks**: Block editor content
- **Shortcodes**: WordPress shortcode syntax

## Webhooks
WordPress doesn't have built-in webhooks, but plugins provide this functionality:
- **WP Webhooks**: Popular webhook plugin
- **Zapier**: Integration platform
- **Custom Solutions**: Hook into WordPress actions

## SEO and Metadata
Popular SEO plugins expose data via REST API:
- **Yoast SEO**: Meta descriptions, focus keywords
- **RankMath**: SEO scores, schema markup
- **All in One SEO**: Title templates, meta tags

## Multisite Support
For WordPress Multisite networks:
- Each site has its own REST API endpoint
- Network-wide endpoints for network administration
- Site-specific authentication required

## SDKs and Libraries
- **JavaScript**: wp-api-client, wpapi
- **PHP**: Built-in WP_REST_Request classes
- **Python**: python-wordpress-xmlrpc, wpapi
- **Ruby**: rubypress
- **Java**: wp-api-java-client

## Useful Resources
- REST API Handbook: https://developer.wordpress.org/rest-api/
- WordPress.com API: https://developer.wordpress.com/docs/api/
- Postman Collection: Available for testing
- WP-CLI: Command line interface for WordPress
- REST API Console: Browser-based API explorer
