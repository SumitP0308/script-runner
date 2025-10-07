# 🚀 Script Runner - Server Hosting Guide

## Quick Deployment Options

### 🖥️ Option 1: Windows Server (Simplest)
```batch
# Run as Administrator
deploy_windows.bat
```
**Best for**: Small teams, internal use, Windows environments

### 🐧 Option 2: Linux Server (Recommended)
```bash
# Run on Ubuntu/CentOS server
sudo ./deploy_production.sh
```
**Best for**: Production environments, better security, scalability

### 🐳 Option 3: Docker (Most Flexible)
```bash
docker-compose up -d
```
**Best for**: Easy deployment, scaling, development

### ☁️ Option 4: Cloud Platforms (Easiest)
- **Heroku**: `git push heroku main`
- **DigitalOcean**: Upload files, set env vars
- **AWS**: Use Elastic Beanstalk
- **Azure**: Use App Service

## 📋 Deployment Checklist

### Before Deployment
- [ ] Choose hosting platform
- [ ] Prepare server/account
- [ ] Update configuration files
- [ ] Set strong passwords
- [ ] Plan domain name

### Security Setup
- [ ] Change default admin password
- [ ] Generate strong SECRET_KEY
- [ ] Configure firewall
- [ ] Set up SSL certificate
- [ ] Enable HTTPS redirect

### After Deployment
- [ ] Test all functionality
- [ ] Set up monitoring
- [ ] Configure backups
- [ ] Document access details
- [ ] Train administrators

## 🌐 Recommended Hosting Providers

### For Small Teams ($5-20/month)
1. **DigitalOcean Droplet** - $6/month
2. **Vultr VPS** - $6/month
3. **Linode** - $5/month
4. **Heroku** - $7/month

### For Enterprise ($50-200/month)
1. **AWS EC2** - Variable pricing
2. **Azure Virtual Machines** - Variable pricing
3. **Google Cloud Platform** - Variable pricing
4. **Dedicated servers** - $50+/month

## 📊 Resource Requirements

### Minimum Requirements
- **CPU**: 1 core
- **RAM**: 1GB
- **Storage**: 10GB
- **Bandwidth**: 1TB/month

### Recommended (10-50 users)
- **CPU**: 2 cores
- **RAM**: 2GB
- **Storage**: 20GB SSD
- **Bandwidth**: Unlimited

### High Load (100+ users)
- **CPU**: 4+ cores
- **RAM**: 4GB+
- **Storage**: 50GB+ SSD
- **Load Balancer**: Yes

## 🔧 Configuration Files Summary

| File | Purpose | Required |
|------|---------|----------|
| `app_production.py` | Production Flask app | ✅ |
| `requirements_production.txt` | Python dependencies | ✅ |
| `.env.example` | Environment variables template | ✅ |
| `Dockerfile` | Docker container | 🐳 |
| `docker-compose.yml` | Docker orchestration | 🐳 |
| `nginx.conf` | Reverse proxy config | 🐧 |
| `deploy_production.sh` | Linux auto-deployment | 🐧 |
| `deploy_windows.bat` | Windows auto-deployment | 🖥️ |
| `Procfile` | Heroku deployment | ☁️ |

## 🚀 Step-by-Step: DigitalOcean Deployment

1. **Create Droplet**
   - Choose Ubuntu 22.04
   - Select $6/month plan
   - Add SSH key

2. **Connect to Server**
   ```bash
   ssh root@your-server-ip
   ```

3. **Upload Files**
   ```bash
   scp -r * root@your-server-ip:/tmp/script-runner/
   ```

4. **Deploy Application**
   ```bash
   cd /tmp/script-runner
   chmod +x deploy_production.sh
   ./deploy_production.sh
   ```

5. **Configure Domain** (Optional)
   - Point domain to server IP
   - Update nginx configuration
   - Get SSL certificate

## 🔒 Security Best Practices

### Essential Security Steps
1. **Strong Passwords**: Use random, complex passwords
2. **SSH Keys**: Disable password authentication
3. **Firewall**: Only allow necessary ports
4. **Updates**: Keep system updated
5. **Backups**: Regular database backups
6. **Monitoring**: Set up log monitoring

### Environment Variables
```bash
# Required
SECRET_KEY=32-character-random-string
ADMIN_PASSWORD=strong-random-password

# Optional
FLASK_DEBUG=False
DATABASE_PATH=/secure/path/to/database
HOST=127.0.0.1  # Internal only with nginx
```

## 📈 Scaling Your Application

### Single Server Optimization
- Use nginx reverse proxy
- Increase Gunicorn workers
- Add database indexing
- Enable caching

### Multi-Server Scaling
- Load balancer (nginx/HAProxy)
- Shared database server
- File storage (NFS/S3)
- Container orchestration (Kubernetes)

## 🔍 Monitoring and Maintenance

### Health Monitoring
```bash
# Check application health
curl http://localhost:5000/health

# Monitor system resources
htop
df -h
free -h
```

### Log Management
```bash
# Application logs
tail -f /opt/script-runner/logs/app.log

# System logs
journalctl -u script-runner -f

# Nginx logs
tail -f /var/log/nginx/access.log
```

### Backup Strategy
```bash
# Daily database backup
0 2 * * * /usr/local/bin/backup-script-runner.sh

# Weekly full backup
0 3 * * 0 tar -czf /backup/script-runner-$(date +%Y%m%d).tar.gz /opt/script-runner
```

## 🆘 Troubleshooting

### Common Issues

**Service won't start**
```bash
sudo systemctl status script-runner
sudo journalctl -u script-runner
```

**Database errors**
```bash
sudo chown -R script-runner:script-runner /opt/script-runner/data
```

**High memory usage**
```bash
# Reduce Gunicorn workers
# Add swap space
# Optimize database queries
```

**Slow response times**
```bash
# Check server resources
# Add nginx caching
# Optimize application code
```

## 💰 Cost Estimation

### Monthly Hosting Costs

| Provider | Plan | CPU | RAM | Storage | Cost |
|----------|------|-----|-----|---------|------|
| DigitalOcean | Basic | 1 core | 1GB | 25GB | $6 |
| Vultr | Regular | 1 core | 1GB | 25GB | $6 |
| Linode | Nanode | 1 core | 1GB | 25GB | $5 |
| Heroku | Basic | Shared | 512MB | - | $7 |
| AWS EC2 | t3.micro | 2 core | 1GB | 8GB | $8.5 |

### Additional Costs
- **Domain name**: $10-15/year
- **SSL certificate**: Free (Let's Encrypt) or $50+/year
- **Backup storage**: $5-20/month
- **Monitoring**: $10-50/month

## 🎯 Next Steps

1. **Choose your hosting option** based on requirements and budget
2. **Follow the deployment guide** for your chosen platform
3. **Configure security settings** and change default passwords
4. **Set up monitoring** and backup procedures
5. **Train your team** on using the application
6. **Plan for scaling** as usage grows

## 📞 Getting Help

- **Documentation**: Check DEPLOYMENT_GUIDE.md
- **Logs**: Always check application and system logs first
- **Community**: Search for Flask/Python deployment guides
- **Professional Help**: Consider hiring a DevOps consultant for enterprise deployments

---

**🎉 Your Script Runner application is ready to be deployed to any server! Choose the option that best fits your needs and follow the corresponding guide.**
