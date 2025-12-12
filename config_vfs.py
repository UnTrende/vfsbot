#!/usr/bin/env python3
"""
VFS Configuration Handler
--------------------------
Loads VFS-specific settings from .env file
"""

import os
from pathlib import Path

class ConfigVFS:
    """Configuration for VFS Global monitoring"""
    
    def __init__(self):
        # Load .env file
        self._load_env_file()
        
        # Telegram settings
        self.BOT_TOKEN = os.getenv('BOT_TOKEN')
        self.CHAT_ID = os.getenv('CHAT_ID')
        
        # VFS login credentials
        self.VFS_EMAIL = os.getenv('VFS_EMAIL')
        self.VFS_PASSWORD = os.getenv('VFS_PASSWORD')
        
        # VFS URLs
        self.VFS_BOOKING_URL = os.getenv('VFS_BOOKING_URL', 'https://visa.vfsglobal.com/are/en/prt/application-detail')
        
        # Monitoring settings
        self.CHECK_INTERVAL_MINUTES = int(os.getenv('CHECK_INTERVAL_MINUTES', '15'))
        self.NO_SLOTS_MESSAGE = os.getenv('NO_SLOTS_MESSAGE', 
            'We are sorry but no appointment slots are currently available')
        
        # Browser settings
        self.HEADLESS = os.getenv('HEADLESS', 'false').lower() == 'true'
        
        # Validate
        self._validate()
    
    def _load_env_file(self):
        """Load environment variables from .env file"""
        env_file = Path('.env')
        if env_file.exists():
            with open(env_file, 'r') as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith('#'):
                        if '=' in line:
                            key, value = line.split('=', 1)
                            value = value.strip().strip('"').strip("'")
                            os.environ[key.strip()] = value
    
    def _validate(self):
        """Validate required settings"""
        missing = []
        
        if not self.BOT_TOKEN:
            missing.append('BOT_TOKEN')
        if not self.CHAT_ID:
            missing.append('CHAT_ID')
        if not self.VFS_EMAIL:
            missing.append('VFS_EMAIL')
        if not self.VFS_PASSWORD:
            missing.append('VFS_PASSWORD')
        
        if missing:
            print("\n" + "=" * 60)
            print("❌ VFS CONFIGURATION ERROR")
            print("=" * 60)
            print(f"Missing required settings: {', '.join(missing)}\n")
            print("Please update your .env file with VFS credentials.")
            print("=" * 60 + "\n")
            raise ValueError(f"Missing configuration: {', '.join(missing)}")
