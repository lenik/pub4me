"""
CLI interface for the Pub4Me application
"""

import logging
from pathlib import Path
from typing import Optional
from .parser import MarkdownParser
from .formatter import FormatterFactory
from .publisher import PublishingManager
from .tracker import EngagementTracker
from .logger import PublishLogger, StatusManager

logger = logging.getLogger(__name__)

class CLI:
    """Command Line Interface for Pub4Me"""
    
    def __init__(self, config):
        self.config = config
        self.parser = MarkdownParser()
        
        # Get configured directories
        dirs = config.get_directories()
        self.input_dir = dirs['input']
        self.output_dir = dirs['output']
        self.logs_dir = dirs['logs']
        
        # Initialize managers
        self.publish_logger = PublishLogger(self.logs_dir)
        self.status_manager = StatusManager(self.output_dir)
        self.publishing_manager = PublishingManager(config, self.publish_logger, self.status_manager)
        self.engagement_tracker = EngagementTracker(config, self.status_manager)
    
    def publish(self, file_path: Optional[str] = None):
        """Publish a specific file or all files in input directory"""
        if file_path:
            self._publish_single_file(file_path)
        else:
            self.publish_all()
    
    def _publish_single_file(self, file_path: str):
        """Publish a single markdown file"""
        try:
            # Parse the file
            metadata, content = self.parser.parse_file(file_path)
            filename = Path(file_path).stem
            
            print(f"Publishing: {metadata.title}")
            print(f"Author: {metadata.author}")
            print(f"Platforms: {metadata.platforms}")
            
            # Get list of platforms to publish to
            platforms = self.parser.get_platforms_list(metadata.platforms)
            
            # Format content for each platform
            content_map = {}
            for platform in platforms:
                formatter = FormatterFactory.get_formatter(platform)
                formatted_content = formatter.format(content, metadata.raw_metadata)
                content_map[platform] = formatted_content
            
            # Publish to all platforms
            results = self.publishing_manager.publish_to_multiple_platforms(
                platforms, content_map, metadata.raw_metadata, filename
            )
            
            # Display results
            for platform, result in results.items():
                if result.success:
                    print(f"✓ {platform}: Published successfully")
                    if result.url:
                        print(f"  URL: {result.url}")
                else:
                    print(f"✗ {platform}: Failed - {result.error}")
            
            print(f"\nPublishing complete for {filename}")
            
        except Exception as e:
            print(f"Error publishing {file_path}: {e}")
            logger.error(f"Publishing error: {e}")
    
    def publish_all(self):
        """Publish all markdown files in input directory"""
        markdown_files = list(self.input_dir.glob("*.md"))
        
        if not markdown_files:
            print(f"No markdown files found in {self.input_dir}")
            return
        
        print(f"Found {len(markdown_files)} markdown files to publish")
        
        for file_path in markdown_files:
            print(f"\n{'='*50}")
            self._publish_single_file(str(file_path))
        
        print(f"\n{'='*50}")
        print("All files processed!")
    
    def status(self, file_path: Optional[str] = None):
        """Show status and engagement metrics"""
        if file_path:
            filename = Path(file_path).stem
            self._show_file_status(filename)
        else:
            self._show_all_status()
    
    def _show_file_status(self, filename: str):
        """Show status for a specific file"""
        status_data = self.status_manager.get_status(filename)
        
        if not status_data:
            print(f"No status data found for {filename}")
            return
        
        print(f"Status for: {filename}")
        print("=" * 40)
        
        for platform, metrics in status_data.items():
            print(f"\n{platform.upper()}:")
            if 'url' in metrics:
                print(f"  URL: {metrics['url']}")
            
            # Display platform-specific metrics
            if platform.lower() in ['twitter', 'x']:
                print(f"  Likes: {metrics.get('likes', 0)}")
                print(f"  Retweets: {metrics.get('retweets', 0)}")
                print(f"  Replies: {metrics.get('replies', 0)}")
            elif platform.lower() == 'medium':
                print(f"  Claps: {metrics.get('claps', 0)}")
                print(f"  Responses: {metrics.get('responses', 0)}")
            elif platform.lower() == 'mastodon':
                print(f"  Likes: {metrics.get('likes', 0)}")
                print(f"  Reblogs: {metrics.get('reblogs', 0)}")
                print(f"  Replies: {metrics.get('replies', 0)}")
            elif platform.lower() == 'reddit':
                print(f"  Score: {metrics.get('score', 0)}")
                print(f"  Comments: {metrics.get('comments', 0)}")
            
            if 'last_updated' in metrics:
                print(f"  Last Updated: {metrics['last_updated']}")
    
    def _show_all_status(self):
        """Show status for all tracked files"""
        tracked_files = self.status_manager.list_tracked_files()
        
        if not tracked_files:
            print("No tracked files found")
            return
        
        print("Status Summary")
        print("=" * 40)
        
        for filename in tracked_files:
            print(f"\n{filename}:")
            status_data = self.status_manager.get_status(filename)
            
            for platform in status_data.keys():
                metrics = status_data[platform]
                status_icon = "✓" if 'url' in metrics else "?"
                print(f"  {status_icon} {platform}")
    
    def update_metrics(self, file_path: Optional[str] = None):
        """Update engagement metrics"""
        if file_path:
            filename = Path(file_path).stem
            print(f"Updating metrics for {filename}...")
            self.engagement_tracker.update_all_metrics(filename)
            print("Metrics updated!")
        else:
            print("Updating metrics for all files...")
            self.engagement_tracker.update_all_files()
            print("All metrics updated!")
    
    def show_logs(self, file_path: Optional[str] = None):
        """Show publishing logs"""
        if file_path:
            filename = Path(file_path).stem
            history = self.publish_logger.get_publish_history(filename)
            
            if not history:
                print(f"No publishing history found for {filename}")
                return
            
            print(f"Publishing history for {filename}:")
            print("=" * 40)
            for entry in history:
                print(entry.strip())
        else:
            # Show recent logs for all files
            log_files = list(self.logs_dir.glob("*.log"))
            
            if not log_files:
                print("No log files found")
                return
            
            print("Recent publishing activity:")
            print("=" * 40)
            
            for log_file in sorted(log_files):
                print(f"\n{log_file.stem}:")
                with open(log_file, 'r') as f:
                    lines = f.readlines()
                    # Show last 3 entries
                    for line in lines[-3:]:
                        print(f"  {line.strip()}")
