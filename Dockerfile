FROM python:3.14-slim-bookworm

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    iputils-ping \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY . .

# Create logs directory with proper permissions
RUN mkdir -p logs && chmod 755 logs

# Create a non-root user for security
RUN useradd -m -u 1000 syncuser && chown -R syncuser:syncuser /app
USER syncuser

# Set environment variables
ENV PYTHONUNBUFFERED=1
ENV LOGS_DIRECTORY=/app/logs

# Create startup script
RUN echo '#!/bin/bash\n\
echo "🚀 Starting ERPNext Biometric Sync Service..."\n\
echo "📋 Configuration:"\n\
echo "   - ERPNext URL: $ERPNEXT_URL"\n\
echo "   - Logs Directory: $LOGS_DIRECTORY"\n\
echo "   - Python Version: $(python --version)"\n\
echo ""\n\
echo "🔍 Checking configuration file..."\n\
if [ ! -f "local_config.py" ]; then\n\
    echo "❌ Error: local_config.py not found!"\n\
    echo "Please ensure the configuration file is mounted."\n\
    exit 1\n\
fi\n\
echo "✅ Configuration file found"\n\
echo ""\n\
echo "🔄 Starting sync process..."\n\
python erpnext_sync.py' > /app/start.sh && chmod +x /app/start.sh

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=40s --retries=3 \
    CMD python -c "import os; exit(0 if os.path.exists('/app/logs') else 1)"

# Run the startup script
CMD ["/app/start.sh"]