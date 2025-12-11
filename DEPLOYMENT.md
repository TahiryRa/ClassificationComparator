# Deployment Guide for ClassificationComparator

This guide covers different deployment scenarios for ClassificationComparator in production environments.

## Table of Contents

- [Prerequisites](#prerequisites)
- [Deployment Options](#deployment-options)
- [Docker Deployment](#docker-deployment)
- [Manual Deployment](#manual-deployment)
- [Cloud Deployment](#cloud-deployment)
- [Configuration](#configuration)
- [Monitoring](#monitoring)
- [Troubleshooting](#troubleshooting)

## Prerequisites

### System Requirements

- **CPU**: 2+ cores recommended
- **RAM**: 4GB minimum, 8GB+ recommended
- **Storage**: 10GB+ available space
- **OS**: Linux (Ubuntu 20.04+), macOS, or Windows with WSL2

### Software Requirements

- Docker 20.10+ and Docker Compose 2.0+, OR
- Python 3.8+ with pip
- Git

## Deployment Options

### 1. Docker Deployment (Recommended)

Docker deployment provides:
- Consistent environment across systems
- Easy scaling and updates
- Isolation from host system
- Simple rollback mechanism

### 2. Manual Deployment

For environments without Docker:
- Direct Python installation
- System package management
- Virtual environment isolation

### 3. Cloud Deployment

Supported platforms:
- AWS (EC2, ECS, Fargate)
- Google Cloud Platform (Compute Engine, Cloud Run)
- Azure (App Service, Container Instances)
- Heroku
- DigitalOcean

## Docker Deployment

### Quick Start

```bash
# Clone the repository
git clone https://github.com/TahiryRa/ClassificationComparator.git
cd ClassificationComparator

# Copy environment configuration
cp .env.example .env

# Edit configuration as needed
nano .env

# Deploy using the deployment script
./deploy.sh
```

The application will be available at http://localhost:8501

### Manual Docker Deployment

```bash
# Build the image
docker-compose build

# Start services
docker-compose up -d

# Check logs
docker-compose logs -f web

# Stop services
docker-compose down
```

### Production Docker Deployment with Nginx

For production with reverse proxy:

```bash
# Start with nginx profile
docker-compose --profile production up -d

# This will start:
# - Web application on port 8501 (internal)
# - Nginx on ports 80 and 443
```

### Docker Configuration Options

Edit `docker-compose.yml` to customize:

```yaml
environment:
  - APP_ENV=production
  - LOG_LEVEL=INFO
  - STREAMLIT_SERVER_PORT=8501
  - ENABLE_CACHE=true
```

### Docker Resource Limits

Adjust resource limits in `docker-compose.yml`:

```yaml
deploy:
  resources:
    limits:
      cpus: '2'
      memory: 4G
    reservations:
      cpus: '1'
      memory: 2G
```

## Manual Deployment

### Installation

```bash
# Clone repository
git clone https://github.com/TahiryRa/ClassificationComparator.git
cd ClassificationComparator

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements-prod.txt

# Copy and configure environment
cp .env.example .env
nano .env
```

### Running the Application

#### Web Interface (Streamlit)

```bash
streamlit run web_gui.py --server.port=8501 --server.address=0.0.0.0
```

#### CLI Interface

```bash
python main.py --dataset iris --model logreg --scaling standard
```

#### GUI Interface (Desktop)

```bash
python main.py --gui
```

### Running as a System Service

Create a systemd service file (`/etc/systemd/system/classification-comparator.service`):

```ini
[Unit]
Description=ClassificationComparator Web Service
After=network.target

[Service]
Type=simple
User=appuser
WorkingDirectory=/opt/classification-comparator
Environment="PATH=/opt/classification-comparator/venv/bin"
ExecStart=/opt/classification-comparator/venv/bin/streamlit run web_gui.py --server.port=8501 --server.address=0.0.0.0
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Enable and start:

```bash
sudo systemctl enable classification-comparator
sudo systemctl start classification-comparator
sudo systemctl status classification-comparator
```

## Cloud Deployment

### AWS EC2

```bash
# Launch EC2 instance (Ubuntu 20.04+, t3.medium or larger)
# SSH into instance
ssh -i your-key.pem ubuntu@your-instance-ip

# Install Docker
sudo apt-get update
sudo apt-get install -y docker.io docker-compose
sudo usermod -aG docker ubuntu

# Deploy application
git clone https://github.com/TahiryRa/ClassificationComparator.git
cd ClassificationComparator
./deploy.sh

# Configure security group to allow port 8501 (or 80/443 with nginx)
```

### AWS ECS/Fargate

Use the provided Dockerfile:

```bash
# Build and push to ECR
aws ecr get-login-password --region region | docker login --username AWS --password-stdin account.dkr.ecr.region.amazonaws.com
docker build -t classification-comparator .
docker tag classification-comparator:latest account.dkr.ecr.region.amazonaws.com/classification-comparator:latest
docker push account.dkr.ecr.region.amazonaws.com/classification-comparator:latest

# Create ECS task definition and service using the image
```

### Google Cloud Run

```bash
# Build and deploy
gcloud builds submit --tag gcr.io/PROJECT_ID/classification-comparator
gcloud run deploy classification-comparator --image gcr.io/PROJECT_ID/classification-comparator --platform managed --region us-central1 --allow-unauthenticated
```

### Heroku

```bash
# Login to Heroku
heroku login

# Create app
heroku create your-app-name

# Set buildpack
heroku buildpacks:set heroku/python

# Deploy
git push heroku main

# Scale
heroku ps:scale web=1
```

### DigitalOcean

Use the Docker deployment method on a DigitalOcean Droplet:

```bash
# Create Droplet with Docker pre-installed
# SSH into droplet
# Follow Docker deployment steps above
```

## Configuration

### Environment Variables

Key configuration options in `.env`:

```bash
# Application
APP_ENV=production          # development, staging, production
DEBUG=false                 # true for development
LOG_LEVEL=INFO             # DEBUG, INFO, WARNING, ERROR, CRITICAL

# Server
STREAMLIT_SERVER_PORT=8501
STREAMLIT_SERVER_ADDRESS=0.0.0.0
STREAMLIT_SERVER_HEADLESS=true

# Performance
ENABLE_CACHE=true
MAX_UPLOAD_SIZE_MB=100

# Security
ALLOWED_ORIGINS=*          # Set specific domains in production
RATE_LIMIT_ENABLED=true
RATE_LIMIT_PER_MINUTE=60
```

### SSL/TLS Configuration

For HTTPS with nginx:

1. Obtain SSL certificates (Let's Encrypt recommended)
2. Place certificates in `./ssl/` directory
3. Update `nginx.conf` to enable HTTPS server block
4. Restart nginx container

```bash
# Using Let's Encrypt with Certbot
sudo certbot certonly --standalone -d your-domain.com
sudo cp /etc/letsencrypt/live/your-domain.com/fullchain.pem ./ssl/cert.pem
sudo cp /etc/letsencrypt/live/your-domain.com/privkey.pem ./ssl/key.pem
docker-compose restart nginx
```

## Monitoring

### Health Checks

The application provides health check endpoints:

```bash
# Health check endpoint
curl http://localhost:8501/_stcore/health

# Docker health check
docker ps  # Check STATUS column
```

### Logs

```bash
# Docker logs
docker-compose logs -f web
docker-compose logs --tail=100 web

# System service logs
sudo journalctl -u classification-comparator -f

# Application logs
tail -f logs/app.log
```

### Metrics

For production monitoring, consider integrating:
- Prometheus for metrics collection
- Grafana for visualization
- ELK Stack for log aggregation
- APM tools (New Relic, Datadog, etc.)

## Troubleshooting

### Common Issues

#### Port Already in Use

```bash
# Find process using port
sudo lsof -i :8501
# Kill process
sudo kill -9 PID
```

#### Memory Issues

```bash
# Check memory usage
docker stats

# Increase Docker memory limits in docker-compose.yml
```

#### Permission Errors

```bash
# Fix ownership
sudo chown -R $USER:$USER .

# Docker without sudo
sudo usermod -aG docker $USER
newgrp docker
```

#### Container Won't Start

```bash
# Check logs
docker-compose logs web

# Rebuild without cache
docker-compose build --no-cache

# Check container status
docker ps -a
```

### Getting Help

- Check logs first
- Review configuration
- Consult GitHub issues
- Contact maintainers

## Scaling

### Horizontal Scaling

For load balancing across multiple instances:

```yaml
# docker-compose.yml
services:
  web:
    deploy:
      replicas: 3
```

Use a load balancer (nginx, HAProxy, or cloud load balancer) to distribute traffic.

### Vertical Scaling

Increase resources for single instance:

```yaml
deploy:
  resources:
    limits:
      cpus: '4'
      memory: 8G
```

## Backup and Recovery

### Data Backup

```bash
# Backup data directory
tar -czf backup-$(date +%Y%m%d).tar.gz data/

# Backup database (if using one)
# docker-compose exec db pg_dump -U user database > backup.sql
```

### Recovery

```bash
# Restore data
tar -xzf backup-20240101.tar.gz

# Restart services
docker-compose restart
```

## Security Best Practices

1. **Use HTTPS** in production
2. **Set strong secrets** for any authentication
3. **Update regularly** - keep dependencies current
4. **Limit access** - use firewall rules
5. **Monitor logs** - watch for suspicious activity
6. **Backup regularly** - maintain recovery capability
7. **Use environment variables** - never commit secrets

## Updates and Maintenance

### Updating the Application

```bash
# Pull latest changes
git pull origin main

# Rebuild and deploy
./deploy.sh

# Or manually
docker-compose down
docker-compose build --no-cache
docker-compose up -d
```

### Rolling Back

```bash
# Stop current version
docker-compose down

# Checkout previous version
git checkout previous-tag

# Deploy
./deploy.sh
```

## Support

For deployment assistance:
- GitHub Issues: [Create an issue](https://github.com/TahiryRa/ClassificationComparator/issues)
- Documentation: [GitHub Wiki](https://github.com/TahiryRa/ClassificationComparator/wiki)
- Email: support@example.com
