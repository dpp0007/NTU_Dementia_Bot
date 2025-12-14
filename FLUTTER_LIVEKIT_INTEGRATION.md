# Flutter LiveKit Integration Guide

## Overview

This document explains how the Flutter app integrates with the LiveKit voice agents for real-time voice communication in the Cognitive Companion system.

## Architecture

```
Flutter App (Port 8080)
    ↓ WebSocket + HTTP
LiveKit Bridge (Port 8001)
    ↓ LiveKit Protocol
LiveKit Server (Port 7880)
    ↓ Agent Connection
LiveKit Agent (Cognitive Engine)
    ↓ Processing
Cognitive Engine → LLM → TTS → Response
```

## Components

### 1. LiveKit Server
- **Purpose**: Real-time communication server
- **Port**: 7880
- **Protocol**: WebRTC/WebSocket
- **Role**: Handles audio streaming between Flutter app and agents

### 2. LiveKit Bridge (NEW)
- **File**: `backend/src/livekit_bridge.py`
- **Port**: 8001
- **Purpose**: Connects Flutter app to LiveKit ecosystem
- **Features**:
  - Session management
  - WebSocket communication
  - Access token generation
  - Room management

### 3. LiveKit Agent
- **File**: `backend/src/agent.py`
- **Purpose**: Voice AI agent with cognitive capabilities
- **Features**:
  - STT (Deepgram Nova-3)
  - LLM (Google Gemini 2.5 Flash)
  - TTS (Murf Falcon)
  - Cognitive Engine integration

### 4. Flutter App
- **File**: `flutter_app/lib/main.dart`
- **Port**: 8080
- **New Services**:
  - `LiveKitService`: Real LiveKit integration
  - `WebSocketService`: Bridge communication
- **Features**:
  - Real-time voice communication
  - Visual voice state indicators
  - Session management

## Integration Flow

### 1. Session Creation
```dart
// Flutter creates session
await liveKitService.createSession(
  userId: 'user_123',
  language: 'en'
);
```

### 2. Room Connection
```dart
// Flutter joins LiveKit room
await liveKitService.joinRoom();
```

### 3. Voice Communication
```
User speaks → Flutter (LiveKit Client) → LiveKit Server → Agent
Agent responds → LiveKit Server → Flutter → User hears
```

### 4. State Synchronization
```
Agent state changes → Bridge WebSocket → Flutter UI updates
```

## Setup Instructions

### 1. Install Dependencies

**Backend:**
```bash
cd backend
uv add livekit-api livekit-agents fastapi uvicorn
```

**Flutter:**
```bash
cd flutter_app
flutter pub add livekit_client
flutter pub get
```

### 2. Start Complete System
```bash
cd backend
python start_complete_system.py
```

This starts:
- LiveKit Server (port 7880)
- LiveKit Bridge (port 8001)
- Session API (port 8000)
- LiveKit Agent (cognitive engine)
- Flutter App (port 8080)

### 3. Test Integration
```bash
cd backend
python test_system_integration.py
```

## Usage

1. **Open Flutter App**: http://localhost:8080
2. **Select Language**: Choose from 10 Indian languages
3. **Start Session**: Creates LiveKit session and joins room
4. **Voice Interaction**: 
   - Tap microphone to start/stop listening
   - Speak naturally
   - Agent responds with voice and cognitive exercises
5. **End Session**: Properly disconnects and cleans up

## Voice States

### Flutter UI States
- **Idle**: Ready to listen (blue microphone)
- **Listening**: Recording user speech (red microphone)
- **Processing**: Agent thinking (orange status)
- **Speaking**: Agent responding (blue status)

### LiveKit Agent States
- **Listening**: STT processing user speech
- **Thinking**: LLM generating response
- **Speaking**: TTS outputting response

## Troubleshooting

### Common Issues

1. **Import Errors in Agent**
   ```bash
   cd backend
   python run_agent.py dev
   ```

2. **Flutter LiveKit Connection**
   - Check LiveKit server is running on port 7880
   - Verify bridge is running on port 8001
   - Check browser console for WebRTC errors

3. **Voice Not Working**
   - Check microphone permissions in browser
   - Verify audio tracks are published/subscribed
   - Check agent logs for STT/TTS errors

4. **WebSocket Connection**
   - Verify bridge WebSocket endpoint: ws://localhost:8001/ws/{session_id}
   - Check network connectivity
   - Look for CORS issues

### Debug Commands

```bash
# Test cognitive engine
cd backend
python -c "from src.cognitive_engine import CognitiveEngine; print('OK')"

# Test agent imports
cd backend
python -c "from src.agent import DementiaCognitiveCompanion; print('OK')"

# Check bridge health
curl http://localhost:8001/health

# Check session API
curl http://localhost:8000/health

# Test Flutter build
cd flutter_app
flutter build web
```

## Key Files Modified

### Backend
- `backend/src/agent.py` - Fixed imports, integrated cognitive engine
- `backend/src/livekit_bridge.py` - NEW: Bridge service
- `backend/run_agent.py` - Fixed import paths
- `backend/start_complete_system.py` - NEW: Complete startup script

### Flutter
- `flutter_app/lib/main.dart` - Real LiveKit integration
- `flutter_app/lib/services/livekit_service.dart` - NEW: LiveKit client
- `flutter_app/pubspec.yaml` - Added livekit_client dependency

## Environment Variables

Ensure these are set in `backend/.env.local`:
```
LIVEKIT_URL=ws://localhost:7880
LIVEKIT_API_KEY=devkey
LIVEKIT_API_SECRET=secret
GOOGLE_API_KEY=your_gemini_key
DEEPGRAM_API_KEY=your_deepgram_key
MURF_API_KEY=your_murf_key
```

## Next Steps

1. **Production Deployment**: Configure proper LiveKit server
2. **Security**: Implement proper authentication and token validation
3. **Monitoring**: Add logging and metrics collection
4. **Error Handling**: Improve error recovery and user feedback
5. **Performance**: Optimize audio quality and latency

## Success Criteria

✅ Flutter app connects to LiveKit server
✅ Real voice communication works
✅ Agent responds with cognitive exercises
✅ UI shows proper voice states
✅ Session management works
✅ Multiple languages supported
✅ Proper cleanup on session end