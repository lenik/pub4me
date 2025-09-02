"""
Configuration management and security for API credentials
"""

import json
import os
from pathlib import Path
from typing import Dict, Any, Optional
from cryptography.fernet import Fernet
import base64

class Config:
    """Configuration manager with encrypted credential storage"""
    
    def __init__(self, config_path: str = "config.json"):
        self.config_path = Path(config_path)
        self.config_data = {}
        self.encryption_key = self._get_or_create_key()
        self.cipher_suite = Fernet(self.encryption_key)
        self.load_config()
    
    def _get_or_create_key(self) -> bytes:
        """Get or create encryption key for credentials"""
        key_file = Path(".encryption_key")
        
        if key_file.exists():
            with open(key_file, 'rb') as f:
                return f.read()
        else:
            key = Fernet.generate_key()
            with open(key_file, 'wb') as f:
                f.write(key)
            # Set restrictive permissions
            os.chmod(key_file, 0o600)
            return key
    
    def load_config(self):
        """Load configuration from file"""
        if not self.config_path.exists():
            self.create_default_config()
        
        with open(self.config_path, 'r') as f:
            self.config_data = json.load(f)
    
    def create_default_config(self):
        """Create default configuration file"""
        default_config = {
            "platforms": {
                "twitter": {
                    "enabled": False,
                    "bearer_token": ""
                },
                "medium": {
                    "enabled": False,
                    "integration_token": ""
                },
                "mastodon": {
                    "enabled": False,
                    "instance": "https://mastodon.social",
                    "access_token": ""
                },
                "reddit": {
                    "enabled": False,
                    "client_id": "",
                    "client_secret": "",
                    "username": "",
                    "password": ""
                },
                "linkedin": {
                    "enabled": False,
                    "access_token": ""
                },
                "facebook": {
                    "enabled": False,
                    "access_token": "",
                    "page_id": ""
                },
                "instagram": {
                    "enabled": False,
                    "access_token": "",
                    "business_account_id": ""
                },
                "pinterest": {
                    "enabled": False,
                    "access_token": "",
                    "board_id": ""
                },
                "tiktok": {
                    "enabled": False,
                    "access_token": ""
                },
                "youtube": {
                    "enabled": False,
                    "access_token": ""
                },
                "telegram": {
                    "enabled": False,
                    "bot_token": "",
                    "chat_id": ""
                },
                "wordpress": {
                    "enabled": False,
                    "access_token": "",
                    "site_id": ""
                },
                "substack": {
                    "enabled": False,
                    "api_key": "",
                    "publication_id": ""
                },
                "squarespace": {
                    "enabled": False,
                    "api_key": "",
                    "site_id": ""
                },
                "wix": {
                    "enabled": False,
                    "api_key": "",
                    "site_id": ""
                },
                "blogger": {
                    "enabled": False,
                    "api_key": "",
                    "blog_id": ""
                },
                "hubpages": {
                    "enabled": False,
                    "username": "",
                    "password": ""
                }
            },
            "third_party": {
                "buffer": {
                    "enabled": False,
                    "access_token": ""
                },
                "ayrshare": {
                    "enabled": False,
                    "api_key": ""
                },
                "hootsuite": {
                    "enabled": False,
                    "access_token": ""
                }
            },
            "settings": {
                "query_interval": "24h",
                "input_directory": "input",
                "output_directory": "output",
                "log_directory": "logs",
                "max_retries": 3,
                "retry_delay": 5
            }
        }
        
        with open(self.config_path, 'w') as f:
            json.dump(default_config, f, indent=2)
        
        self.config_data = default_config
        print(f"Created default configuration at {self.config_path}")
        print("Please update the configuration with your API credentials.")
    
    def get_platform_config(self, platform: str) -> Dict[str, Any]:
        """Get configuration for specific platform"""
        return self.config_data.get("platforms", {}).get(platform, {})
    
    def get_third_party_config(self, service: str) -> Dict[str, Any]:
        """Get configuration for third-party service"""
        return self.config_data.get("third_party", {}).get(service, {})
    
    def get_setting(self, key: str, default: Any = None) -> Any:
        """Get general setting"""
        return self.config_data.get("settings", {}).get(key, default)
    
    def is_platform_enabled(self, platform: str) -> bool:
        """Check if platform is enabled"""
        return self.get_platform_config(platform).get("enabled", False)
    
    def get_enabled_platforms(self) -> list[str]:
        """Get list of enabled platforms"""
        enabled = []
        for platform, config in self.config_data.get("platforms", {}).items():
            if config.get("enabled", False):
                enabled.append(platform)
        return enabled
    
    def encrypt_credential(self, credential: str) -> str:
        """Encrypt a credential"""
        if not credential:
            return ""
        encrypted = self.cipher_suite.encrypt(credential.encode())
        return base64.b64encode(encrypted).decode()
    
    def decrypt_credential(self, encrypted_credential: str) -> str:
        """Decrypt a credential"""
        if not encrypted_credential:
            return ""
        try:
            encrypted_bytes = base64.b64decode(encrypted_credential.encode())
            decrypted = self.cipher_suite.decrypt(encrypted_bytes)
            return decrypted.decode()
        except Exception:
            # If decryption fails, assume it's plain text (for backward compatibility)
            return encrypted_credential
    
    def update_platform_credential(self, platform: str, key: str, value: str):
        """Update and encrypt platform credential"""
        if "platforms" not in self.config_data:
            self.config_data["platforms"] = {}
        if platform not in self.config_data["platforms"]:
            self.config_data["platforms"][platform] = {}
        
        # Encrypt sensitive credentials
        sensitive_keys = ["api_key", "api_secret", "access_token", "access_token_secret", 
                         "integration_token", "client_secret", "password"]
        
        if key in sensitive_keys:
            value = self.encrypt_credential(value)
        
        self.config_data["platforms"][platform][key] = value
        self.save_config()
    
    def save_config(self):
        """Save configuration to file"""
        with open(self.config_path, 'w') as f:
            json.dump(self.config_data, f, indent=2)
    
    def get_directories(self) -> Dict[str, Path]:
        """Get configured directories"""
        settings = self.config_data.get("settings", {})
        
        dirs = {
            "input": Path(settings.get("input_directory", "input")),
            "output": Path(settings.get("output_directory", "output")),
            "logs": Path(settings.get("log_directory", "logs"))
        }
        
        # Create directories if they don't exist
        for dir_path in dirs.values():
            dir_path.mkdir(exist_ok=True)
        
        return dirs
