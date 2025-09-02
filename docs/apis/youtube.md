# YouTube Data API Documentation

## Overview
YouTube Data API v3 allows developers to upload videos, manage channels, retrieve video information, and interact with YouTube's platform programmatically. It uses OAuth 2.0 for authentication and has specific quotas and restrictions.

## Authentication
- **OAuth 2.0**: Required for most operations
- **API Key**: For public data access (read-only)
- **Service Account**: For server-to-server applications
- **Quota Management**: Daily quota limits apply

## Base URL
```
https://www.googleapis.com/youtube/v3/
```

## Authentication Setup

### 1. Google Cloud Project Setup
1. Go to https://console.cloud.google.com/
2. Create new project or select existing
3. Enable YouTube Data API v3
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
- `https://www.googleapis.com/auth/youtube`: Full access
- `https://www.googleapis.com/auth/youtube.upload`: Upload videos
- `https://www.googleapis.com/auth/youtube.readonly`: Read-only access
- `https://www.googleapis.com/auth/youtubepartner`: Partner access

## Core Operations

### 1. Upload Video
**Endpoint**: `POST /videos`

**Headers**:
```
Authorization: Bearer {access_token}
Content-Type: application/json
```

**Parameters**:
- `part`: snippet,status,recordingDetails
- `uploadType`: multipart or resumable

**Request Body** (Metadata):
```json
{
  "snippet": {
    "title": "Amazing Video Title",
    "description": "This is an amazing video about... #youtube #video",
    "tags": ["tutorial", "education", "howto"],
    "categoryId": "22",
    "defaultLanguage": "en",
    "defaultAudioLanguage": "en"
  },
  "status": {
    "privacyStatus": "private",
    "embeddable": true,
    "license": "youtube",
    "publicStatsViewable": true,
    "publishAt": "2024-01-01T12:00:00.000Z"
  },
  "recordingDetails": {
    "recordingDate": "2024-01-01T10:00:00.000Z"
  }
}
```

**Privacy Status Options**:
- `private`: Only you can see
- `unlisted`: Anyone with link can see
- `public`: Everyone can see
- `privateListed`: Scheduled for later

**Response**:
```json
{
  "kind": "youtube#video",
  "etag": "etag_value",
  "id": "video_id_here",
  "snippet": {
    "publishedAt": "2024-01-01T12:00:00Z",
    "channelId": "channel_id_here",
    "title": "Amazing Video Title",
    "description": "Video description",
    "thumbnails": {
      "default": {
        "url": "https://i.ytimg.com/vi/video_id/default.jpg",
        "width": 120,
        "height": 90
      }
    },
    "channelTitle": "Channel Name",
    "categoryId": "22"
  },
  "status": {
    "uploadStatus": "uploaded",
    "privacyStatus": "private"
  }
}
```

### 2. Resumable Upload Process
**Step 1 - Initialize Upload**:
```
POST https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status
Authorization: Bearer {access_token}
Content-Type: application/json
X-Upload-Content-Length: {file_size}
X-Upload-Content-Type: video/*

{metadata_json}
```

**Step 2 - Upload Video Data**:
```
PUT {upload_url_from_step1}
Content-Length: {file_size}
Content-Type: video/mp4

{binary_video_data}
```

### 3. Update Video
**Endpoint**: `PUT /videos`

**Request Body**:
```json
{
  "id": "video_id_here",
  "snippet": {
    "title": "Updated Video Title",
    "description": "Updated description",
    "categoryId": "22"
  },
  "status": {
    "privacyStatus": "public"
  }
}
```

### 4. Delete Video
**Endpoint**: `DELETE /videos`

**Parameters**:
- `id`: Video ID to delete

**Response**: 204 No Content on success

### 5. Get Video Details
**Endpoint**: `GET /videos`

**Parameters**:
- `part`: snippet,contentDetails,statistics,status
- `id`: Video ID(s) - comma separated

**Response**:
```json
{
  "kind": "youtube#videoListResponse",
  "etag": "etag_value",
  "items": [
    {
      "kind": "youtube#video",
      "etag": "video_etag",
      "id": "video_id",
      "snippet": {
        "publishedAt": "2024-01-01T12:00:00Z",
        "channelId": "channel_id",
        "title": "Video Title",
        "description": "Video description",
        "thumbnails": {},
        "channelTitle": "Channel Name",
        "tags": ["tag1", "tag2"],
        "categoryId": "22"
      },
      "contentDetails": {
        "duration": "PT4M13S",
        "dimension": "2d",
        "definition": "hd",
        "caption": "false"
      },
      "statistics": {
        "viewCount": "1000",
        "likeCount": "50",
        "commentCount": "10"
      },
      "status": {
        "uploadStatus": "processed",
        "privacyStatus": "public",
        "license": "youtube",
        "embeddable": true,
        "publicStatsViewable": true
      }
    }
  ]
}
```

### 6. Search Videos
**Endpoint**: `GET /search`

**Parameters**:
- `part`: snippet
- `q`: Search query
- `type`: video,channel,playlist
- `order`: relevance,date,rating,viewCount,title
- `maxResults`: Max 50

## Channel Operations

### 1. Get Channel Info
**Endpoint**: `GET /channels`

**Parameters**:
- `part`: snippet,contentDetails,statistics,brandingSettings
- `mine`: true (for authenticated user's channel)
- `id`: Channel ID(s)

### 2. Update Channel
**Endpoint**: `PUT /channels`

### 3. Get Channel Videos
**Endpoint**: `GET /search`

**Parameters**:
- `channelId`: Channel ID
- `type`: video
- `order`: date

## Playlist Operations

### 1. Create Playlist
**Endpoint**: `POST /playlists`

**Request Body**:
```json
{
  "snippet": {
    "title": "My Playlist",
    "description": "Playlist description"
  },
  "status": {
    "privacyStatus": "private"
  }
}
```

### 2. Add Video to Playlist
**Endpoint**: `POST /playlistItems`

**Request Body**:
```json
{
  "snippet": {
    "playlistId": "playlist_id_here",
    "resourceId": {
      "kind": "youtube#video",
      "videoId": "video_id_here"
    }
  }
}
```

## Comments

### 1. Get Video Comments
**Endpoint**: `GET /commentThreads`

**Parameters**:
- `part`: snippet,replies
- `videoId`: Video ID
- `order`: time,relevance

### 2. Reply to Comment
**Endpoint**: `POST /comments`

**Request Body**:
```json
{
  "snippet": {
    "parentId": "parent_comment_id",
    "textOriginal": "Reply text here"
  }
}
```

## Thumbnails

### 1. Upload Custom Thumbnail
**Endpoint**: `POST /thumbnails/set`

**Parameters**:
- `videoId`: Video ID

**Request Body**: Binary image data (JPEG, GIF, BMP, PNG)

**Requirements**:
- Max 2MB file size
- Recommended 1280x720 resolution
- 16:9 aspect ratio
- Verified channel required

## Analytics and Reports

### 1. YouTube Analytics API
Separate API for detailed analytics:
- Channel performance metrics
- Video performance data
- Audience demographics
- Revenue reports (for monetized channels)

**Base URL**: `https://youtubeanalytics.googleapis.com/v2/`

## Video Categories
Common category IDs:
- `1`: Film & Animation
- `2`: Autos & Vehicles
- `10`: Music
- `15`: Pets & Animals
- `17`: Sports
- `19`: Travel & Events
- `20`: Gaming
- `22`: People & Blogs
- `23`: Comedy
- `24`: Entertainment
- `25`: News & Politics
- `26`: Howto & Style
- `27`: Education
- `28`: Science & Technology

## Video Requirements

### Technical Specifications
- **Format**: MP4, MOV, AVI, WMV, FLV, WebM
- **Size**: Max 256GB or 12 hours
- **Resolution**: Up to 8K (7680x4320)
- **Frame Rate**: 24, 25, 30, 48, 50, 60 fps
- **Audio**: AAC-LC, MP3, PCM, Vorbis

### Content Guidelines
- Follow YouTube Community Guidelines
- No copyrighted content without permission
- Age-appropriate content marking
- Accurate metadata and descriptions
- Original or properly licensed content

## Quota and Rate Limits
- **Daily Quota**: 10,000 units per day (default)
- **Upload Cost**: 1600 units per video
- **Read Operations**: 1-100 units depending on complexity
- **Write Operations**: 50-400 units
- **Quota Increase**: Available through Google Cloud Console

## Error Handling
**Error Response Format**:
```json
{
  "error": {
    "errors": [
      {
        "domain": "youtube.video",
        "reason": "forbidden",
        "message": "The request cannot be completed because you have exceeded your quota."
      }
    ],
    "code": 403,
    "message": "The request cannot be completed because you have exceeded your quota."
  }
}
```

**Common Error Codes**:
- `400`: Bad Request - Invalid parameters
- `401`: Unauthorized - Invalid credentials
- `403`: Forbidden - Quota exceeded or insufficient permissions
- `404`: Not Found - Resource doesn't exist
- `409`: Conflict - Duplicate resource

## Best Practices
1. **Optimize Uploads**: Use resumable uploads for large files
2. **Batch Requests**: Combine multiple operations
3. **Quota Management**: Monitor and optimize quota usage
4. **Error Handling**: Implement retry logic with exponential backoff
5. **Thumbnails**: Upload custom thumbnails for better engagement
6. **Metadata**: Use descriptive titles and tags
7. **Privacy**: Set appropriate privacy levels
8. **Scheduling**: Use publishAt for scheduled releases

## Content Strategy
- **SEO Optimization**: Use relevant keywords in titles and descriptions
- **Thumbnails**: Eye-catching, high-quality thumbnails
- **Tags**: Relevant and specific tags
- **Descriptions**: Detailed, keyword-rich descriptions
- **Playlists**: Organize content into themed playlists
- **Engagement**: Encourage likes, comments, subscriptions

## SDKs and Libraries
- **Python**: google-api-python-client
- **JavaScript**: googleapis (Node.js)
- **Java**: google-api-java-client
- **PHP**: google-api-php-client
- **C#**: Google.Apis.YouTube.v3
- **Ruby**: google-api-client

## Useful Resources
- YouTube Data API Documentation: https://developers.google.com/youtube/v3/
- Google Cloud Console: https://console.cloud.google.com/
- YouTube Creator Academy: https://creatoracademy.youtube.com/
- YouTube Help Center: https://support.google.com/youtube/
- Community Guidelines: https://www.youtube.com/howyoutubeworks/policies/community-guidelines/
