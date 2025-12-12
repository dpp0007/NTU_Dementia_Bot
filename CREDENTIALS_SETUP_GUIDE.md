# Required Credentials Setup Guide

## 🔑 Essential Credentials You Need to Obtain

### 1. LiveKit (Real-time Communication)
**Where to get:** [LiveKit Cloud](https://cloud.livekit.io/)
- Sign up for LiveKit Cloud account
- Create a new project
- **Required credentials:**
  - `LIVEKIT_URL` - Your project's WebSocket URL (e.g., `wss://your-project.livekit.cloud`)
  - `LIVEKIT_API_KEY` - API key from project settings
  - `LIVEKIT_API_SECRET` - API secret from project settings

### 2. MongoDB Database
**Option A: MongoDB Atlas (Recommended - Cloud)**
- Go to [MongoDB Atlas](https://www.mongodb.com/atlas)
- Create free cluster
- **Required credentials:**
  - `MONGODB_URI` - Connection string (e.g., `mongodb+srv://username:password@cluster.mongodb.net/dementia_agent`)

**Option B: Local MongoDB**
- Install MongoDB locally
- **Required credentials:**
  - `MONGODB_URI=mongodb://localhost:27017/dementia_agent`

### 3. Deepgram (Speech-to-Text)
**Where to get:** [Deepgram Console](https://console.deepgram.com/)
- Sign up for Deepgram account
- Get $200 free credits
- **Required credentials:**
  - `DEEPGRAM_API_KEY` - API key from console

### 4. Google Gemini (Large Language Model)
**Where to get:** [Google AI Studio](https://aistudio.google.com/)
- Sign up for Google AI Studio
- Create API key
- **Required credentials:**
  - `GOOGLE_API_KEY` - API key for Gemini 2.5 Flash

### 5. Murf.ai (Text-to-Speech)
**Where to get:** [Murf.ai API](https://murf.ai/api)
- Sign up for Murf.ai account
- Apply for API access (may require approval)
- **Required credentials:**
  - `MURF_API_KEY` - API key
  - `MURF_API_SECRET` - API secret

### 6. Redis (Caching & Sessions)
**Option A: Redis Cloud (Recommended)**
- Go to [Redis Cloud](https://redis.com/redis-enterprise-cloud/)
- Create free database
- **Required credentials:**
  - `REDIS_URL` - Connection URL with credentials

**Option B: Local Redis**
- Install Redis locally
- **Required credentials:**
  - `REDIS_URL=redis://localhost:6379`

---

## 🔧 Optional but Recommended Credentials

### 7. Azure Cognitive Services (Voice Emotion Analysis)
**Where to get:** [Azure Portal](https://portal.azure.com/)
- Create Speech Services resource
- **Optional credentials:**
  - `AZURE_SPEECH_KEY` - Subscription key
  - `AZURE_SPEECH_REGION` - Resource region

### 8. AWS S3 (File Storage)
**Where to get:** [AWS Console](https://aws.amazon.com/console/)
- Create S3 bucket
- Create IAM user with S3 permissions
- **Optional credentials:**
  - `AWS_ACCESS_KEY_ID` - IAM access key
  - `AWS_SECRET_ACCESS_KEY` - IAM secret key
  - `AWS_S3_BUCKET` - Bucket name
  - `AWS_REGION` - AWS region

### 9. Email Service (Notifications)
**Option A: Gmail SMTP**
- Enable 2FA on Gmail account
- Generate app password
- **Credentials:**
  - `SMTP_USERNAME` - Your Gmail address
  - `SMTP_PASSWORD` - App password (not regular password)

**Option B: SendGrid**
- Sign up at [SendGrid](https://sendgrid.com/)
- Create API key
- **Credentials:**
  - `SENDGRID_API_KEY` - API key

### 10. Twilio (Emergency SMS)
**Where to get:** [Twilio Console](https://console.twilio.com/)
- Sign up for Twilio account
- Get phone number
- **Optional credentials:**
  - `EMERGENCY_SMS_API_KEY` - Account SID
  - `EMERGENCY_SMS_API_SECRET` - Auth Token

### 11. Monitoring & Analytics
**Sentry (Error Tracking)**
- Sign up at [Sentry.io](https://sentry.io/)
- Create project
- **Credentials:**
  - `SENTRY_DSN` - Project DSN

**Google Analytics (Usage Analytics)**
- Create property in [Google Analytics](https://analytics.google.com/)
- **Credentials:**
  - `NEXT_PUBLIC_GOOGLE_ANALYTICS_ID` - Tracking ID

---

## 🚀 Quick Setup Steps

### Step 1: Copy Environment Files
```bash
# Backend
cp backend/.env.example backend/.env.local

# Frontend  
cp frontend/.env.example frontend/.env.local
```

### Step 2: Fill in Essential Credentials
Start with these minimum required credentials:
1. **LiveKit** - For real-time communication
2. **MongoDB** - For data storage
3. **Deepgram** - For speech recognition
4. **Google Gemini** - For AI responses
5. **Murf.ai** - For text-to-speech
6. **Redis** - For caching

### Step 3: Generate Security Keys
```bash
# Generate JWT secret (32+ characters)
openssl rand -base64 32

# Generate app secret key
openssl rand -base64 32

# Generate encryption key
openssl rand -base64 32
```

### Step 4: Test Connections
```bash
# Test MongoDB connection
mongosh "your_mongodb_uri"

# Test Redis connection
redis-cli -u "your_redis_url" ping
```

---

## 💰 Cost Estimates (Monthly)

### Free Tier Options:
- **LiveKit Cloud**: 10,000 minutes free
- **MongoDB Atlas**: 512MB free cluster
- **Deepgram**: $200 free credits
- **Google Gemini**: Generous free tier
- **Redis Cloud**: 30MB free
- **Sentry**: 5,000 errors/month free

### Paid Tiers (for production):
- **LiveKit**: ~$0.004/minute
- **MongoDB Atlas**: ~$9/month (M10 cluster)
- **Deepgram**: ~$0.0043/minute
- **Murf.ai**: ~$19/month (10 hours)
- **Redis Cloud**: ~$5/month (100MB)

**Estimated monthly cost for moderate usage: $50-100**

---

## 🔒 Security Best Practices

### Environment File Security:
```bash
# Never commit .env files to git
echo ".env*" >> .gitignore
echo "!.env.example" >> .gitignore

# Set proper file permissions
chmod 600 .env.local
```

### Credential Rotation:
- Rotate API keys every 90 days
- Use different keys for development/production
- Monitor API usage for anomalies
- Enable API key restrictions where possible

### Production Deployment:
- Use environment variables, not .env files
- Use secrets management (AWS Secrets Manager, Azure Key Vault)
- Enable API key IP restrictions
- Set up monitoring and alerting

---

## 🧪 Testing Your Setup

### Backend Test:
```bash
cd backend
uv sync
uv run python -c "
import os
from dotenv import load_dotenv
load_dotenv('.env.local')

# Test essential credentials
required = ['LIVEKIT_URL', 'MONGODB_URI', 'DEEPGRAM_API_KEY', 'GOOGLE_API_KEY']
for key in required:
    if os.getenv(key):
        print(f'✅ {key}: Set')
    else:
        print(f'❌ {key}: Missing')
"
```

### Frontend Test:
```bash
cd frontend
npm install
npm run build
```

This setup guide ensures you have all necessary credentials to run your dementia cognitive companion agent successfully.