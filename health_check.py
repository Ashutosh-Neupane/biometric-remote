#!/usr/bin/env python3
"""
Health check script for biometric sync service
This script runs inside the Docker container to verify service health
"""

import os
import sys
import json
import time
from datetime import datetime, timedelta

def check_config_file():
    """Check if configuration file exists and is valid"""
    if not os.path.exists('/app/local_config.py'):
        print("❌ Configuration file not found")
        return False
    
    try:
        import local_config
        if not hasattr(local_config, 'ERPNEXT_API_KEY'):
            print("❌ Invalid configuration: missing API key")
            return False
        print("✅ Configuration file is valid")
        return True
    except Exception as e:
        print(f"❌ Configuration error: {e}")
        return False

def check_logs_directory():
    """Check if logs directory exists and is writable"""
    logs_dir = '/app/logs'
    if not os.path.exists(logs_dir):
        try:
            os.makedirs(logs_dir)
            print("✅ Created logs directory")
        except Exception as e:
            print(f"❌ Cannot create logs directory: {e}")
            return False
    
    # Test write access
    test_file = os.path.join(logs_dir, 'health_check.tmp')
    try:
        with open(test_file, 'w') as f:
            f.write('health check')
        os.remove(test_file)
        print("✅ Logs directory is writable")
        return True
    except Exception as e:
        print(f"❌ Logs directory not writable: {e}")
        return False

def check_recent_activity():
    """Check if sync service has recent activity"""
    status_file = '/app/logs/status.json'
    if not os.path.exists(status_file):
        print("⚠️  No status file found (service may be starting)")
        return True  # Don't fail health check if service is just starting
    
    try:
        with open(status_file, 'r') as f:
            status = json.load(f)
        
        last_sync = status.get('last_sync_time')
        if last_sync:
            last_sync_time = datetime.fromisoformat(last_sync.replace('Z', '+00:00'))
            time_diff = datetime.now() - last_sync_time.replace(tzinfo=None)
            
            if time_diff > timedelta(minutes=30):  # No sync in 30 minutes
                print(f"⚠️  Last sync was {time_diff} ago")
                return False
            else:
                print(f"✅ Recent sync activity: {time_diff} ago")
                return True
        else:
            print("⚠️  No sync time recorded")
            return True
    except Exception as e:
        print(f"⚠️  Cannot read status file: {e}")
        return True  # Don't fail health check for status file issues

def main():
    """Main health check function"""
    print(f"🏥 Health Check - {datetime.now().isoformat()}")
    print("=" * 50)
    
    checks = [
        ("Configuration", check_config_file),
        ("Logs Directory", check_logs_directory),
        ("Recent Activity", check_recent_activity)
    ]
    
    all_passed = True
    for check_name, check_func in checks:
        print(f"\n🔍 Checking {check_name}...")
        if not check_func():
            all_passed = False
    
    print("\n" + "=" * 50)
    if all_passed:
        print("✅ All health checks passed")
        sys.exit(0)
    else:
        print("❌ Some health checks failed")
        sys.exit(1)

if __name__ == "__main__":
    main()