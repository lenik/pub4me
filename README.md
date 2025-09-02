# Pub4Me - Markdown Auto-Publish & Interaction Tracker

An automated tool for publishing Markdown content across multiple online platforms and tracking engagement metrics.

## Features

- **Multi-Platform Publishing**: Supports Twitter/X, Medium, Mastodon, Reddit, and more
- **API-First Approach**: Uses platform APIs for reliable publishing
- **Engagement Tracking**: Monitors likes, shares, comments, and other metrics
- **Secure Configuration**: Encrypted storage of API credentials
- **Flexible Formatting**: Automatically formats content for each platform
- **Comprehensive Logging**: Detailed logs and status tracking

## Supported Platforms

### Social Networks
- Twitter/X
- Facebook
- Instagram
- LinkedIn
- Reddit
- Mastodon
- Pinterest
- TikTok
- YouTube
- Telegram

### Blogging Platforms
- Medium
- Substack
- WordPress.com
- Squarespace
- Wix
- Blogger

### Third-Party Services
- Buffer
- Ayrshare
- Hootsuite

## Installation

1. Clone or download the repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Configuration

1. Run the application once to generate the default configuration:
```bash
python main.py publish
```

2. Edit `config.json` with your API credentials:
```json
{
  "platforms": {
    "twitter": {
      "enabled": true,
      "bearer_token": "your_bearer_token_here"
    },
    "medium": {
      "enabled": true,
      "integration_token": "your_integration_token_here"
    }
  }
}
```

## Markdown Format

Create Markdown files with YAML front matter:

```markdown
---
title: Your Article Title
author: Your Name
date: 2025-09-02
tags: automation, markdown, publishing
keywords: auto-publish, API
platforms: Twitter, Medium, Mastodon
---

# Your Content Starts Here

Your markdown content goes here...
```

## Usage

### Publishing

Publish a specific file:
```bash
python main.py publish --file input/my-article.md
```

Publish all files in the input directory:
```bash
python main.py publish
```

### Check Status

View engagement metrics for a specific file:
```bash
python main.py status --file input/my-article.md
```

View status for all published content:
```bash
python main.py status
```

### Update Metrics

Refresh engagement metrics:
```bash
python main.py all
```

## Directory Structure

```
pub4me/
├── main.py              # Main entry point
├── config.json          # Configuration file (created automatically)
├── requirements.txt     # Python dependencies
├── src/                 # Source code
│   ├── parser.py        # Markdown and YAML parsing
│   ├── formatter.py     # Platform-specific formatting
│   ├── publisher.py     # Publishing logic
│   ├── tracker.py       # Engagement tracking
│   ├── config.py        # Configuration management
│   ├── logger.py        # Logging utilities
│   └── cli.py           # Command-line interface
├── input/               # Place your markdown files here
├── output/              # Status files (.status)
└── logs/                # Publishing logs (.log)
```

## Security

- API credentials are encrypted using Fernet encryption
- Encryption key is stored in `.encryption_key` with restricted permissions
- Never commit credentials to version control

## Platform-Specific Notes

### Twitter/X
- Requires Bearer Token from Twitter API v2
- Content is automatically truncated to 280 characters

### Medium
- Requires Integration Token from Medium settings
- Supports HTML formatting and up to 5 tags

### Mastodon
- Requires instance URL and access token
- Supports native Markdown formatting

### Reddit
- Requires app credentials and user authentication
- Specify target subreddit in metadata

## Logging

The application creates two types of files:

### Log Files (.log)
```
[2025-09-02T10:30:00] Twitter: SUCCESS – https://twitter.com/.../status/...
[2025-09-02T10:32:15] Medium: FAILED – "Authentication error"
```

### Status Files (.status)
```json
{
  "Twitter": {
    "url": "https://twitter.com/.../status/...",
    "likes": 123,
    "retweets": 45,
    "replies": 7
  },
  "Medium": {
    "url": "https://medium.com/...",
    "claps": 67,
    "responses": 3
  }
}
```

## Troubleshooting

### Common Issues

1. **Authentication Errors**: Verify API credentials in `config.json`
2. **Missing Dependencies**: Run `pip install -r requirements.txt`
3. **File Not Found**: Ensure markdown files are in the `input/` directory
4. **Invalid YAML**: Check front matter syntax in markdown files

### Getting API Credentials

- **Twitter**: Create app at https://developer.twitter.com/
- **Medium**: Get token from https://medium.com/me/settings
- **Mastodon**: Generate token in your instance's settings
- **Reddit**: Create app at https://www.reddit.com/prefs/apps

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is open source. Please check the license file for details.

## Support

For issues and questions:
1. Check the troubleshooting section
2. Review platform-specific documentation
3. Open an issue on the repository
