#!/bin/bash

# Production deployment script for Script Runner
# This script helps deploy the application to a Linux server

set -e

echo "🚀 Script Runner Production Deployment"
echo "======================================="

# Configuration
APP_NAME="script-runner"
APP_DIR="/opt/script-runner"
SERVICE_USER="script-runner"
PYTHON_VERSION="3.11"

# Check if running as root
if [ "$EUID" -ne 0 ]; then
    echo "❌ Please run this script as root (use sudo)"
    exit 1
fi

echo "📦 Installing system dependencies..."
apt-get update
apt-get install -y python3 python3-pip python3-venv nginx supervisor curl git

# Create application user
echo "👤 Creating application user..."
if ! id "$SERVICE_USER" &>/dev/null; then
    useradd -r -m -s /bin/bash "$SERVICE_USER"
fi

# Create application directory
echo "📁 Setting up application directory..."
mkdir -p "$APP_DIR"
mkdir -p "$APP_DIR/data"
mkdir -p "$APP_DIR/logs"
mkdir -p "$APP_DIR/temp_scripts"

# Copy application files
echo "📋 Copying application files..."
cp -r . "$APP_DIR/"
chown -R "$SERVICE_USER:$SERVICE_USER" "$APP_DIR"

# Set up Python virtual environment
echo "🐍 Setting up Python virtual environment..."
sudo -u "$SERVICE_USER" python3 -m venv "$APP_DIR/venv"
sudo -u "$SERVICE_USER" "$APP_DIR/venv/bin/pip" install -r "$APP_DIR/requirements_production.txt"

# Create environment file
echo "⚙️ Creating environment configuration..."
cat > "$APP_DIR/.env" << EOF
SECRET_KEY=$(openssl rand -hex 32)
FLASK_DEBUG=False
HOST=127.0.0.1
PORT=5000
DATABASE_PATH=$APP_DIR/data/script_runner.db
ADMIN_PASSWORD=$(openssl rand -base64 12)
EOF

chown "$SERVICE_USER:$SERVICE_USER" "$APP_DIR/.env"
chmod 600 "$APP_DIR/.env"

# Create systemd service
echo "🔧 Creating systemd service..."
cat > "/etc/systemd/system/$APP_NAME.service" << EOF
[Unit]
Description=Script Runner Web Application
After=network.target

[Service]
Type=exec
User=$SERVICE_USER
Group=$SERVICE_USER
WorkingDirectory=$APP_DIR
Environment=PATH=$APP_DIR/venv/bin
EnvironmentFile=$APP_DIR/.env
ExecStart=$APP_DIR/venv/bin/gunicorn --bind 127.0.0.1:5000 --workers 4 --timeout 120 app_production:app
ExecReload=/bin/kill -s HUP \$MAINPID
Restart=always
RestartSec=3

[Install]
WantedBy=multi-user.target
EOF

# Configure nginx
echo "🌐 Configuring nginx..."
cat > "/etc/nginx/sites-available/$APP_NAME" << EOF
server {
    listen 80;
    server_name _;  # Replace with your domain

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto \$scheme;
    }

    location /health {
        proxy_pass http://127.0.0.1:5000/health;
        access_log off;
    }
}
EOF

# Enable nginx site
ln -sf "/etc/nginx/sites-available/$APP_NAME" "/etc/nginx/sites-enabled/"
rm -f /etc/nginx/sites-enabled/default

# Test nginx configuration
nginx -t

# Start and enable services
echo "🔄 Starting services..."
systemctl daemon-reload
systemctl enable "$APP_NAME"
systemctl start "$APP_NAME"
systemctl enable nginx
systemctl restart nginx

# Wait a moment for services to start
sleep 5

# Check service status
echo "✅ Checking service status..."
if systemctl is-active --quiet "$APP_NAME"; then
    echo "✅ Script Runner service is running"
else
    echo "❌ Script Runner service failed to start"
    systemctl status "$APP_NAME"
    exit 1
fi

if systemctl is-active --quiet nginx; then
    echo "✅ Nginx is running"
else
    echo "❌ Nginx failed to start"
    systemctl status nginx
    exit 1
fi

# Show admin credentials
echo ""
echo "🎉 Deployment completed successfully!"
echo "====================================="
echo "Application URL: http://$(hostname -I | awk '{print $1}')"
echo "Admin username: admin"
echo "Admin password: $(grep ADMIN_PASSWORD $APP_DIR/.env | cut -d'=' -f2)"
echo ""
echo "Service management commands:"
echo "  sudo systemctl status $APP_NAME"
echo "  sudo systemctl restart $APP_NAME"
echo "  sudo systemctl logs -f $APP_NAME"
echo ""
echo "Configuration files:"
echo "  Application: $APP_DIR"
echo "  Environment: $APP_DIR/.env"
echo "  Service: /etc/systemd/system/$APP_NAME.service"
echo "  Nginx: /etc/nginx/sites-available/$APP_NAME"
