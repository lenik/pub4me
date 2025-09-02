#!/usr/bin/env python3
"""
Markdown Auto-Publish & Interaction Tracker Tool
Main entry point for the application
"""

import argparse
import sys
from pathlib import Path
from src.cli import CLI
from src.config import Config
from src.logger import setup_logging

def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(description='Markdown Auto-Publish & Tracker Tool')
    parser.add_argument('command', choices=['publish', 'status', 'all'], 
                       help='Command to execute')
    parser.add_argument('--file', '-f', type=str, 
                       help='Specific markdown file to process')
    parser.add_argument('--config', '-c', type=str, default='config.json',
                       help='Configuration file path')
    parser.add_argument('--verbose', '-v', action='store_true',
                       help='Enable verbose logging')
    
    args = parser.parse_args()
    
    # Setup logging
    setup_logging(verbose=args.verbose)
    
    # Initialize configuration
    config = Config(args.config)
    
    # Initialize CLI
    cli = CLI(config)
    
    try:
        if args.command == 'publish':
            cli.publish(args.file)
        elif args.command == 'status':
            cli.status(args.file)
        elif args.command == 'all':
            cli.publish_all()
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()
