# Complete Startup Guide - Cognitive Companion

## Overview
This guide provides step-by-step instructions to run the complete Cognitive Companion system with real-time session progress and language tracking.

## Architecture
```
Frontend (Next.js) ←→ Session API (FastAPI) ←→ LiveKit Agent (Python)
     ↓                        ↓                        ↓
  Port 3000              Port 8001               LiveKit Cloud
```

## Prerequisites
- Python 3.9+ with pip/uv
- Node.js 18+ with pnpm
- Internet connection for LiveKit Cloud

## Step 1: Start the Session API

### Option A: Using Python directly
```bash
cd backend
python simple_session_api.py
```

### Option B: Using the startup script
```bash
cd backend
python start_api.py
```

**Expected Output:**
```
🚀 Starting Simple Cognitive Companion Session API...
📡 API will be available at: http://localhost:8001
📖 API docs will be available at: http://localhost:8001/docs
🔍 Health check: http://localhost:8001/health
INFO:     Uvicorn running on http://0.0.0.0:8001
```

**Verify API is running:**
```bash
# Test health endpoint
curl http://localhost:8001/health

# Expected response:
{"status":"healthy","service":"simple_session_api","sessions":0}
```

## Step 2: Start the LiveKit Agent

```bash
cd backend
uv run python src/agent.py dev
```

**Expected Output:**
```
✅ Google Gemini 2.5 Flash initialized successfully
INFO:agent:Cognitive Engine initialized
INFO:livekit.agents:Agent started
```

## Step 3: Start the Frontend

```bash
cd frontend
pnpm run dev
```

**Expected Output:**
```
▲ Next.js 15.5.2
- Local:        http://localhost:3000
- ready in 2.1s
```

## Step 4: Test the Complete System

1. **Open Browser**: Navigate to http://localhost:3000
2. **Check Session Progress**: Should show "Language Selection" mode
3. **Check Language Display**: Should show "English" in header
4. **Start Voice Session**: Click the microphone button
5. **Monitor Progress**: Watch the progress bar update automatically

## API Endpoints Available

### Session State
```bash
GET http://localhost:8001/session/{user_id}/{room_name}/state
```

### Session Progress
```bash
GET http://localhost:8001/session/{user_id}/{room_name}/progress
```

### Session Language
```bash
GET http://localhost:8001/session/{user_id}/{room_name}/language
```

### Set Language
```bash
POST http://localhost:8001/session/{user_id}/{room_name}/language/{language_code}
```

### List All Sessions (Debug)
```bash
GET http://localhost:8001/sessions
```

## Features Working

### ✅ Real-Time Session Progress
- Progress bar shows actual completion percentage
- Mode descriptions update dynamically
- Exercise count tracks real progress
- Time estimates show remaining session time

### ✅ Language Integration
- Displays selected language in native script
- Shows language confirmation status
- Supports all 10 Indian languages
- Real-time language switching

### ✅ Voice Animation
- Lottie animation responds to voice states
- Smooth transitions between modes
- Accessibility support (reduced motion)
- Fallback for animation loading issues

### ✅ Microphone Integration
- LiveKit microphone toggle working
- Visual feedback for mic state
- Proper error handling

## Troubleshooting

### Session API Not Starting
```bash
# Check if port 8001 is in use
netstat -an | findstr :8001

# Install missing dependencies
pip install fastapi uvicorn pydantic
```

### Frontend API Connection Issues
```bash
# Check environment variable
echo $NEXT_PUBLIC_SESSION_API_URL

# Should be: http://localhost:8001
```

### Agent Import Errors
```bash
# Fix Python path issues
cd backend
export PYTHONPATH="${PYTHONPATH}:$(pwd)/src"
python src/agent.py dev
```

### LiveKit Connection Issues
```bash
# Check environment variables
cat backend/.env.local | grep LIVEKIT
cat frontend/.env.local | grep LIVEKIT
```

## Development Workflow

### 1. Backend Development
```bash
# Terminal 1: Session API
cd backend && python simple_session_api.py

# Terminal 2: LiveKit Agent
cd backend && uv run python src/agent.py dev
```

### 2. Frontend Development
```bash
# Terminal 3: Next.js Dev Server
cd frontend && pnpm run dev
```

### 3. Testing Changes
- Session API: Auto-reloads on file changes
- Agent: Restart manually after changes
- Frontend: Auto-reloads on file changes

## Production Deployment

### Session API
```bash
# Using gunicorn for production
pip install gunicorn
gunicorn -w 4 -k uvicorn.workers.UvicornWorker simple_session_api:app --bind 0.0.0.0:8001
```

### Frontend
```bash
cd frontend
pnpm run build
pnpm run start
```

## Monitoring & Debugging

### API Health Check
```bash
curl http://localhost:8001/health
```

### Session Debugging
```bash
# List all active sessions
curl http://localhost:8001/sessions

# Get specific session state
curl http://localhost:8001/session/user123/room456/state
```

### Frontend Console
- Open browser DevTools
- Check Console for API errors
- Monitor Network tab for API calls

## Environment Variables

### Backend (.env.local)
```
LIVEKIT_URL=wss://murf-tts-0pewh21d.livekit.cloud
LIVEKIT_API_KEY=your_api_key
LIVEKIT_API_SECRET=your_api_secret
GOOGLE_API_KEY=your_google_api_key
```

### Frontend (.env.local)
```
NEXT_PUBLIC_LIVEKIT_URL=wss://murf-tts-0pewh21d.livekit.cloud
NEXT_PUBLIC_SESSION_API_URL=http://localhost:8001
```

## Success Indicators

### ✅ System is Working When:
1. Session API health check returns 200 OK
2. Frontend loads without console errors
3. Progress bar shows real percentages
4. Language display shows correct language
5. Microphone button toggles properly
6. Voice animation responds to states

### ❌ Common Issues:
1. "Failed to fetch" → Session API not running
2. "Import Error" → Python path issues
3. "Connection failed" → LiveKit credentials
4. "Animation not loading" → Orb.lottie file missing

## Next Steps

1. **Connect to Real Backend**: Replace simple API with full cognitive engine
2. **Add WebSocket Support**: Real-time updates instead of polling
3. **Implement Authentication**: Secure user sessions
4. **Add Persistence**: Database storage for session history
5. **Performance Optimization**: Caching and connection pooling