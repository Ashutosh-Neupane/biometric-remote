#!/bin/bash
echo "🚀 Starting ERPNext Biometric Sync Service..."
echo "📋 Configuration:"
echo "   - ERPNext URL: $ERPNEXT_URL"
echo "   - Logs Directory: $LOGS_DIRECTORY"
echo "   - Python Version: $(python --version)"
echo ""
echo "🔍 Checking configuration file..."
if [ ! -f "local_config.py" ]; then
    echo "❌ Error: local_config.py not found!"
    echo "Please ensure the configuration file is mounted."
    exit 1
fi
echo "✅ Configuration file found"
echo ""
echo "🔄 Starting sync process..."
python erpnext_sync.py
