# 🚀 Deployment Guide

Complete guide for deploying Google Trends Analyzer to various platforms.

## 📋 Table of Contents
- [Streamlit Cloud](#streamlit-cloud)
- [Heroku](#heroku)
- [Docker](#docker)
- [AWS](#aws)
- [Local Network](#local-network)

## ☁️ Streamlit Cloud (Recommended)

### Prerequisites
- GitHub account
- Streamlit Cloud account (free)

### Steps

1. **Push to GitHub**
```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/yourusername/google-trends-analyzer.git
git push -u origin main
```

2. **Deploy to Streamlit Cloud**
- Go to [share.streamlit.io](https://share.streamlit.io)
- Click "New app"
- Select your repository
- Set main file: `app.py`
- Click "Deploy"

3. **Configure**
- Add secrets if needed
- Set Python version: 3.9
- Done! Your app is live

**URL**: `https://yourusername-google-trends-analyzer.streamlit.app`

## 🔷 Heroku

### Prerequisites
- Heroku account
- Heroku CLI installed

### Setup Files

Create `Procfile`:
```
web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
```

Create `runtime.txt`:
```
python-3.9.18
```

### Deploy

```bash
# Login to Heroku
heroku login

# Create app
heroku create your-app-name

# Deploy
git push heroku main

# Open app
heroku open
```

## 🐳 Docker

### Dockerfile

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### Build and Run

```bash
# Build image
docker build -t google-trends-analyzer .

# Run container
docker run -p 8501:8501 google-trends-analyzer

# Access at http://localhost:8501
```

### Docker Compose

Create `docker-compose.yml`:
```yaml
version: '3.8'

services:
  app:
    build: .
    ports:
      - "8501:8501"
    environment:
      - STREAMLIT_SERVER_PORT=8501
    restart: unless-stopped
```

Run:
```bash
docker-compose up -d
```

## ☁️ AWS

### EC2 Deployment

1. **Launch EC2 Instance**
- Ubuntu 22.04 LTS
- t2.micro (free tier)
- Open port 8501

2. **Connect and Setup**
```bash
# SSH into instance
ssh -i your-key.pem ubuntu@your-ec2-ip

# Update system
sudo apt update && sudo apt upgrade -y

# Install Python
sudo apt install python3-pip -y

# Clone repository
git clone https://github.com/yourusername/google-trends-analyzer.git
cd google-trends-analyzer

# Install dependencies
pip3 install -r requirements.txt

# Run with nohup
nohup streamlit run app.py --server.port=8501 --server.address=0.0.0.0 &
```

3. **Access**
- URL: `http://your-ec2-ip:8501`

### AWS Elastic Beanstalk

1. Install EB CLI
```bash
pip install awsebcli
```

2. Initialize
```bash
eb init -p python-3.9 google-trends-analyzer
```

3. Create environment
```bash
eb create google-trends-env
```

4. Deploy
```bash
eb deploy
```

## 🌐 Local Network

### Share on Local Network

```bash
# Find your IP
# Windows: ipconfig
# Mac/Linux: ifconfig

# Run with network access
streamlit run app.py --server.address=0.0.0.0

# Access from other devices
# http://YOUR_LOCAL_IP:8501
```

### Ngrok (Public URL)

```bash
# Install ngrok
# Download from https://ngrok.com

# Run app
streamlit run app.py

# In another terminal
ngrok http 8501

# Use the ngrok URL to access publicly
```

## 🔒 Security Considerations

### Environment Variables

Create `.env`:
```
GOOGLE_TRENDS_API_KEY=your_key_here
SECRET_KEY=your_secret_key
```

Load in app:
```python
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv('GOOGLE_TRENDS_API_KEY')
```

### HTTPS

For production, always use HTTPS:
- Streamlit Cloud: Automatic HTTPS
- Heroku: Automatic HTTPS
- AWS: Use Load Balancer with SSL certificate
- Custom: Use Nginx with Let's Encrypt

## 📊 Monitoring

### Streamlit Cloud
- Built-in analytics
- View logs in dashboard
- Monitor resource usage

### Custom Deployment
```python
# Add logging
import logging

logging.basicConfig(
    filename='app.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
```

## 🔄 CI/CD

### GitHub Actions

Already configured in `.github/workflows/python-app.yml`

### Auto-deploy on Push

Streamlit Cloud and Heroku auto-deploy on git push to main branch.

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Find process
lsof -i :8501

# Kill process
kill -9 <PID>
```

### Memory Issues
- Increase instance size
- Optimize data caching
- Reduce cache TTL

### Rate Limits
- Implement request queuing
- Add user authentication
- Use multiple API keys

## 📝 Post-Deployment

1. **Test thoroughly**
- Try different keywords
- Test all features
- Check mobile responsiveness

2. **Monitor performance**
- Check response times
- Monitor error rates
- Track user analytics

3. **Update regularly**
```bash
git pull origin main
# Restart service
```

## 🎉 Success!

Your Google Trends Analyzer is now deployed and accessible!

---

**Need help?** Open an issue on GitHub.
