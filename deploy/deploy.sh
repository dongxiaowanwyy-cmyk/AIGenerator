#!/bin/bash
# AI Tester Deployment Script for Linux Server
# Usage: bash deploy.sh

set -e

echo "=========================================="
echo "  AI Test Case Generator - Deployment"
echo "=========================================="

# Configuration
APP_DIR="/opt/ai-tester"
VENV_DIR="$APP_DIR/venv"
LOG_DIR="/var/log/ai-tester"
SERVICE_USER="www-data"

# Check if running as root
if [ "$EUID" -ne 0 ]; then
    echo "Please run as root (sudo bash deploy.sh)"
    exit 1
fi

# Create directories
echo "[1/6] Creating directories..."
mkdir -p $APP_DIR
mkdir -p $LOG_DIR
mkdir -p $APP_DIR/data
mkdir -p $APP_DIR/temp

# Copy application files
echo "[2/6] Copying application files..."
cp -r . $APP_DIR/
rm -rf $APP_DIR/.git $APP_DIR/deploy

# Create virtual environment
echo "[3/6] Setting up Python environment..."
python3 -m venv $VENV_DIR
source $VENV_DIR/bin/activate
pip install --upgrade pip
pip install -r $APP_DIR/requirements.txt

# Set permissions
echo "[4/6] Setting permissions..."
chown -R $SERVICE_USER:$SERVICE_USER $APP_DIR
chown -R $SERVICE_USER:$SERVICE_USER $LOG_DIR
chmod 755 $APP_DIR
chmod 700 $APP_DIR/.streamlit 2>/dev/null || true

# Install systemd service
echo "[5/6] Installing systemd service..."
cp $APP_DIR/deploy/systemd.service /etc/systemd/system/ai-tester.service
systemctl daemon-reload
systemctl enable ai-tester

# Configure Nginx (optional)
if command -v nginx &> /dev/null; then
    echo "[6/6] Configuring Nginx..."
    cp $APP_DIR/deploy/nginx.conf /etc/nginx/sites-available/ai-tester
    ln -sf /etc/nginx/sites-available/ai-tester /etc/nginx/sites-enabled/
    nginx -t && systemctl reload nginx
else
    echo "[6/6] Nginx not found, skipping..."
fi

echo ""
echo "=========================================="
echo "  Deployment Complete!"
echo "=========================================="
echo ""
echo "Next steps:"
echo "1. Edit /etc/systemd/system/ai-tester.service"
echo "   - Set your DEEPSEEK_API_KEY"
echo ""
echo "2. Start the service:"
echo "   systemctl start ai-tester"
echo ""
echo "3. Check status:"
echo "   systemctl status ai-tester"
echo ""
echo "4. View logs:"
echo "   tail -f /var/log/ai-tester/app.log"
echo ""


