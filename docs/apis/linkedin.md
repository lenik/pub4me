# LinkedIn API Documentation

## Overview
LinkedIn's API allows developers to create posts, manage company pages, and access professional network data. The API uses OAuth 2.0 for authentication and follows REST principles.

## Authentication
- **OAuth 2.0**: Required for all operations
- **Access Token**: Bearer token for API requests
- **Scopes**: Different permissions for various operations
- **Client Registration**: Required through LinkedIn Developer Portal

## Base URL
```
https://api.linkedin.com/v2/
```

## Authentication Setup

### 1. Register Application
1. Go to https://www.linkedin.com/developers/
2. Create new app
3. Configure OAuth 2.0 settings
4. Get Client ID and Client Secret

### 2. OAuth 2.0 Flow
**Authorization URL**:
```
https://www.linkedin.com/oauth/v2/authorization?response_type=code&client_id={client_id}&redirect_uri={redirect_uri}&scope={scopes}
```

**Token Exchange**:
```
POST https://www.linkedin.com/oauth/v2/accessToken
Content-Type: application/x-www-form-urlencoded

grant_type=authorization_code&code={auth_code}&client_id={client_id}&client_secret={client_secret}&redirect_uri={redirect_uri}
```

## Scopes
- `r_liteprofile`: Basic profile info
- `r_emailaddress`: Email address
- `w_member_social`: Post on behalf of user
- `r_organization_social`: Read organization posts
- `w_organization_social`: Post on behalf of organization

## Core Operations

### 1. Create Post (UGC Post API)
**Endpoint**: `POST /ugcPosts`

**Headers**:
```
Authorization: Bearer {access_token}
Content-Type: application/json
X-Restli-Protocol-Version: 2.0.0
```

**Request Body** (Personal Post):
```json
{
  "author": "urn:li:person:{person_id}",
  "lifecycleState": "PUBLISHED",
  "specificContent": {
    "com.linkedin.ugc.ShareContent": {
      "shareCommentary": {
        "text": "Your post content here with #hashtags"
      },
      "shareMediaCategory": "NONE"
    }
  },
  "visibility": {
    "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
  }
}
```

**Request Body** (With Link):
```json
{
  "author": "urn:li:person:{person_id}",
  "lifecycleState": "PUBLISHED",
  "specificContent": {
    "com.linkedin.ugc.ShareContent": {
      "shareCommentary": {
        "text": "Check out this article!"
      },
      "shareMediaCategory": "ARTICLE",
      "media": [
        {
          "status": "READY",
          "description": {
            "text": "Article description"
          },
          "originalUrl": "https://example.com/article",
          "title": {
            "text": "Article Title"
          }
        }
      ]
    }
  },
  "visibility": {
    "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
  }
}
```

**Response**:
```json
{
  "id": "urn:li:ugcPost:6844785523593134080",
  "author": "urn:li:person:1234567890",
  "lifecycleState": "PUBLISHED",
  "created": {
    "time": 1640995200000
  }
}
```

### 2. Create Organization Post
**Request Body**:
```json
{
  "author": "urn:li:organization:{organization_id}",
  "lifecycleState": "PUBLISHED",
  "specificContent": {
    "com.linkedin.ugc.ShareContent": {
      "shareCommentary": {
        "text": "Company announcement!"
      },
      "shareMediaCategory": "NONE"
    }
  },
  "visibility": {
    "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
  }
}
```

### 3. Get Post
**Endpoint**: `GET /ugcPosts/{ugc_post_id}`

**Response**:
```json
{
  "id": "urn:li:ugcPost:6844785523593134080",
  "author": "urn:li:person:1234567890",
  "lifecycleState": "PUBLISHED",
  "specificContent": {
    "com.linkedin.ugc.ShareContent": {
      "shareCommentary": {
        "text": "Your post content"
      }
    }
  },
  "created": {
    "time": 1640995200000
  }
}
```

### 4. Delete Post
**Endpoint**: `DELETE /ugcPosts/{ugc_post_id}`

**Response**: 204 No Content on success

### 5. Get Profile Information
**Endpoint**: `GET /people/~`

**Response**:
```json
{
  "id": "1234567890",
  "firstName": {
    "localized": {
      "en_US": "John"
    }
  },
  "lastName": {
    "localized": {
      "en_US": "Doe"
    }
  },
  "profilePicture": {
    "displayImage": "urn:li:digitalmediaAsset:C4D03AQHqUi8XJz8AaQ"
  }
}
```

### 6. Get Organization Information
**Endpoint**: `GET /organizations/{organization_id}`

### 7. Upload Media
**Endpoint**: `POST /assets?action=registerUpload`

**Request Body**:
```json
{
  "registerUploadRequest": {
    "recipes": [
      "urn:li:digitalmediaRecipe:feedshare-image"
    ],
    "owner": "urn:li:person:{person_id}",
    "serviceRelationships": [
      {
        "relationshipType": "OWNER",
        "identifier": "urn:li:userGeneratedContent"
      }
    ]
  }
}
```

## Media Categories
- `NONE`: Text-only post
- `ARTICLE`: Link preview
- `IMAGE`: Single image
- `VIDEO`: Video content

## Visibility Options
- `PUBLIC`: Visible to everyone
- `CONNECTIONS`: Only connections can see
- `LOGGED_IN`: Only logged-in LinkedIn members

## Post Analytics

### 1. Get Post Statistics
**Endpoint**: `GET /organizationalEntityShareStatistics`

**Parameters**:
- `q=organizationalEntity`
- `organizationalEntity=urn:li:organization:{id}`
- `ugcPosts=List({ugc_post_ids})`

**Response**:
```json
{
  "elements": [
    {
      "totalShareStatistics": {
        "shareCount": 10,
        "likeCount": 50,
        "commentCount": 5,
        "impressionCount": 1000,
        "clickCount": 100
      },
      "organizationalEntity": "urn:li:organization:123456"
    }
  ]
}
```

## Company Pages

### 1. Get Company Updates
**Endpoint**: `GET /shares`

**Parameters**:
- `q=owners`
- `owners=urn:li:organization:{organization_id}`
- `sortBy=CREATED`

### 2. Get Company Followers
**Endpoint**: `GET /networkSizes/{organization_id}`

**Parameters**:
- `edgeType=CompanyFollowedByMember`

## Rate Limits
- **Personal Posts**: 100 posts per day
- **Company Posts**: 100 posts per day per company page
- **API Calls**: Varies by endpoint and application type
- **Throttling**: Implemented per application

## Error Codes
- `400`: Bad Request - Invalid parameters
- `401`: Unauthorized - Invalid token
- `403`: Forbidden - Insufficient permissions
- `404`: Not Found - Resource doesn't exist
- `429`: Too Many Requests - Rate limit exceeded
- `500`: Internal Server Error

## Error Response Format
```json
{
  "serviceErrorCode": 100,
  "message": "Not enough permissions to access: POST-/ugcPosts",
  "status": 403
}
```

## Best Practices
1. Use appropriate scopes for your use case
2. Cache profile and organization data
3. Implement proper error handling
4. Respect rate limits
5. Use rich media when possible
6. Include relevant hashtags
7. Monitor post performance
8. Follow LinkedIn's content guidelines

## Content Guidelines
- Professional and business-focused content
- No spam or promotional content
- Respect intellectual property
- Follow community standards
- Use appropriate language and tone

## Webhooks
LinkedIn doesn't provide webhooks for most events. You need to poll for:
- New comments on posts
- Post engagement metrics
- Profile updates

## SDKs and Libraries
- **Python**: python-linkedin, linkedin-api
- **JavaScript**: linkedin-api-client
- **Java**: linkedin-j
- **PHP**: linkedin-api-php-client
- **Ruby**: linkedin-oauth2

## Migration Notes
- **Share API**: Deprecated, use UGC Posts API
- **Company Updates**: Use UGC Posts with organization author
- **Articles API**: Read-only, cannot create new articles via API

## Useful Resources
- Developer Portal: https://www.linkedin.com/developers/
- API Documentation: https://docs.microsoft.com/en-us/linkedin/
- Marketing Developer Platform: For advertising APIs
- Partner Program: For advanced integrations
- Content Guidelines: https://www.linkedin.com/help/linkedin/answer/47545
