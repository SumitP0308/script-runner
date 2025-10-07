# Script Runner Application - Server Deployment Guide

## 🚀 Deployment Options

### Option 1: Traditional Linux Server (VPS/Dedicated Server)

#### Prerequisites
- Ubuntu 20.04+ or CentOS 8+ server
- Root access or sudo privileges
- Python 3.8+ installed
- At least 1GB RAM and 10GB disk space

#### Quick Deployment
```bash
# 1. Copy files to your server
scp -r * user@your-server:/tmp/script-runner/

# 2. SSH into your server
ssh user@your-server

# 3. Run the deployment script
cd /tmp/script-runner
sudo chmod +x deploy_production.sh
sudo ./deploy_production.sh
```

The deployment script will:
- ✅ Install system dependencies (Python, nginx, supervisor)
- ✅ Create application user and directories
- ✅ Set up Python virtual environment
- ✅ Configure systemd service
- ✅ Set up nginx reverse proxy
- ✅ Generate secure admin password
- ✅ Start all services

#### Manual Deployment Steps
If you prefer manual deployment:

```bash
# 1. Install dependencies
sudo apt update
sudo apt install python3 python3-pip python3-venv nginx supervisor

# 2. Create application directory
sudo mkdir -p /opt/script-runner
sudo cp -r * /opt/script-runner/

# 3. Set up virtual environment
cd /opt/script-runner
python3 -m venv venv
source venv/bin/activate
pip install -r requirements_production.txt

# 4. Create environment file
cp .env.example .env
# Edit .env with your configurations

# 5. Set up systemd service
sudo cp script-runner.service /etc/systemd/system/
sudo systemctl enable script-runner
sudo systemctl start script-runner

# 6. Configure nginx
sudo cp nginx.conf /etc/nginx/sites-available/script-runner
sudo ln -s /etc/nginx/sites-available/script-runner /etc/nginx/sites-enabled/
sudo systemctl restart nginx
```

### Option 2: Docker Deployment

#### Prerequisites
- Docker and Docker Compose installed
- Basic Docker knowledge

#### Quick Start
```bash
# 1. Clone/copy the application files
git clone <your-repo> script-runner
cd script-runner

# 2. Build and run with Docker Compose
docker-compose up -d

# 3. Access the application
# http://your-server-ip:5000
```

#### Custom Docker Deployment
```bash
# Build the image
docker build -t script-runner .

# Run the container
docker run -d \
  --name script-runner \
  -p 5000:5000 \
  -e SECRET_KEY="your-secret-key" \
  -e ADMIN_PASSWORD="your-admin-password" \
  -v script-data:/app/data \
  script-runner
```

### Option 3: Cloud Platform Deployment

#### Heroku
```bash
# 1. Install Heroku CLI
# 2. Create Heroku app
heroku create your-app-name

# 3. Set environment variables
heroku config:set SECRET_KEY="your-secret-key"
heroku config:set ADMIN_PASSWORD="your-admin-password"

# 4. Create Procfile
echo "web: gunicorn app_production:app" > Procfile

# 5. Deploy
git add .
git commit -m "Deploy to Heroku"
git push heroku main
```

#### DigitalOcean App Platform
1. Create a new app on DigitalOcean
2. Connect your Git repository
3. Set environment variables:
   - `SECRET_KEY`
   - `ADMIN_PASSWORD`
   - `FLASK_DEBUG=False`
4. Deploy

#### AWS Elastic Beanstalk
1. Install AWS CLI and EB CLI
2. Initialize Elastic Beanstalk:
   ```bash
   eb init
   eb create script-runner-env
   eb deploy
   ```

## 🔧 Configuration

### Environment Variables
```bash
SECRET_KEY=your-super-secret-key-here
FLASK_DEBUG=False
HOST=0.0.0.0
PORT=5000
DATABASE_PATH=/app/data/script_runner.db
ADMIN_PASSWORD=your-secure-admin-password
```

### Nginx Configuration
- Default configuration is included in `nginx.conf`
- Modify server name to match your domain
- Add SSL certificate for HTTPS

### Security Considerations
1. **Change default admin password**
2. **Use strong SECRET_KEY**
3. **Enable HTTPS with SSL certificate**
4. **Configure firewall rules**
5. **Regular backups of database**

## 📊 Monitoring and Maintenance

### Service Management
```bash
# Check service status
sudo systemctl status script-runner

# Restart service
sudo systemctl restart script-runner

# View logs
sudo journalctl -u script-runner -f

# Nginx logs
sudo tail -f /var/log/nginx/access.log
sudo tail -f /var/log/nginx/error.log
```

### Database Backup
```bash
# Create backup
cp /opt/script-runner/data/script_runner.db /backup/script_runner_$(date +%Y%m%d).db

# Automated backup script
#!/bin/bash
BACKUP_DIR="/backup"
DB_PATH="/opt/script-runner/data/script_runner.db"
DATE=$(date +%Y%m%d_%H%M%S)
cp "$DB_PATH" "$BACKUP_DIR/script_runner_$DATE.db"
find "$BACKUP_DIR" -name "script_runner_*.db" -mtime +7 -delete
```

### Updates and Maintenance
```bash
# Update application
cd /opt/script-runner
git pull origin main
source venv/bin/activate
pip install -r requirements_production.txt
sudo systemctl restart script-runner
```

## 🌐 Domain and SSL Setup

### Domain Configuration
1. Point your domain to server IP
2. Update nginx configuration with your domain
3. Restart nginx

### SSL Certificate (Let's Encrypt)
```bash
# Install certbot
sudo apt install certbot python3-certbot-nginx

# Get certificate
sudo certbot --nginx -d your-domain.com

# Auto-renewal
sudo crontab -e
# Add: 0 12 * * * /usr/bin/certbot renew --quiet
```

## 🔍 Troubleshooting

### Common Issues

1. **Service won't start**
   ```bash
   sudo journalctl -u script-runner -f
   # Check logs for errors
   ```

2. **Database permission errors**
   ```bash
   sudo chown -R script-runner:script-runner /opt/script-runner/data
   ```

3. **Nginx configuration errors**
   ```bash
   sudo nginx -t
   # Test configuration syntax
   ```

4. **Port already in use**
   ```bash
   sudo netstat -tlnp | grep :5000
   # Find what's using the port
   ```

### Performance Tuning
- Increase Gunicorn workers for more traffic
- Configure nginx caching
- Use database connection pooling
- Monitor resource usage

## 📈 Scaling

### Horizontal Scaling
- Use load balancer (nginx, HAProxy)
- Multiple application instances
- Shared database storage

### Vertical Scaling
- Increase server resources
- More Gunicorn workers
- Optimize database queries

## 🔒 Security Hardening

1. **Firewall configuration**
   ```bash
   sudo ufw enable
   sudo ufw allow 22    # SSH
   sudo ufw allow 80    # HTTP
   sudo ufw allow 443   # HTTPS
   ```

2. **Regular updates**
   ```bash
   sudo apt update && sudo apt upgrade
   ```

3. **Fail2ban for SSH protection**
   ```bash
   sudo apt install fail2ban
   ```

4. **Regular security audits**
   - Monitor logs
   - Update dependencies
   - Review user access

## 📞 Support

- Application logs: `/opt/script-runner/logs/`
- System logs: `journalctl -u script-runner`
- Nginx logs: `/var/log/nginx/`
- Database: `/opt/script-runner/data/script_runner.db`
