"""
Logging and status file management
"""

import logging
import json
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, Optional

def setup_logging(verbose: bool = False):
    """Setup application logging"""
    level = logging.DEBUG if verbose else logging.INFO
    
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler('pub4me.log')
        ]
    )

class PublishLogger:
    """Handles logging of publishing activities"""
    
    def __init__(self, log_directory: Path):
        self.log_directory = log_directory
        self.log_directory.mkdir(exist_ok=True)
    
    def log_publish_attempt(self, filename: str, platform: str, status: str, 
                          url: Optional[str] = None, error: Optional[str] = None):
        """Log a publishing attempt"""
        log_file = self.log_directory / f"{filename}.log"
        timestamp = datetime.now().isoformat()
        
        if status == "SUCCESS" and url:
            log_entry = f"[{timestamp}] {platform}: SUCCESS – {url}\n"
        elif status == "FAILED" and error:
            log_entry = f"[{timestamp}] {platform}: FAILED – \"{error}\"\n"
        else:
            log_entry = f"[{timestamp}] {platform}: {status}\n"
        
        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(log_entry)
    
    def get_publish_history(self, filename: str) -> list[str]:
        """Get publishing history for a file"""
        log_file = self.log_directory / f"{filename}.log"
        
        if not log_file.exists():
            return []
        
        with open(log_file, 'r', encoding='utf-8') as f:
            return f.readlines()

class StatusManager:
    """Manages status files with engagement metrics"""
    
    def __init__(self, output_directory: Path):
        self.output_directory = output_directory
        self.output_directory.mkdir(exist_ok=True)
    
    def update_status(self, filename: str, platform: str, metrics: Dict[str, Any]):
        """Update status file with engagement metrics"""
        status_file = self.output_directory / f"{filename}.status"
        
        # Load existing status or create new
        if status_file.exists():
            with open(status_file, 'r', encoding='utf-8') as f:
                status_data = json.load(f)
        else:
            status_data = {}
        
        # Update platform metrics
        status_data[platform] = {
            **metrics,
            "last_updated": datetime.now().isoformat()
        }
        
        # Save updated status
        with open(status_file, 'w', encoding='utf-8') as f:
            json.dump(status_data, f, indent=2, ensure_ascii=False)
    
    def get_status(self, filename: str) -> Dict[str, Any]:
        """Get current status for a file"""
        status_file = self.output_directory / f"{filename}.status"
        
        if not status_file.exists():
            return {}
        
        with open(status_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def get_platform_status(self, filename: str, platform: str) -> Dict[str, Any]:
        """Get status for specific platform"""
        status_data = self.get_status(filename)
        return status_data.get(platform, {})
    
    def list_tracked_files(self) -> list[str]:
        """List all files with status tracking"""
        status_files = list(self.output_directory.glob("*.status"))
        return [f.stem for f in status_files]
