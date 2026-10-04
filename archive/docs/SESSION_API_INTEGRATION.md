# Session API Integration

## Overview
The Session API provides real-time session state information to the frontend, enabling dynamic progress tracking and language display based on the backend cognitive engine state.

## Architecture

```
Frontend (React) ←→ Session API (FastAPI) ←→ Cognitive Engine (Python)
```

## API Endpoints

### 1. Session State
**GET** `/session/{user_id}/{room_name}/state`

Returns complete session state including:
- Current mode and step
- Language selection
- Exercise progress
- Session score and difficulty
- Duration and progress percentage

### 2. Session Progress
**GET** `/session/{user_id}/{room_name}/progress`

Returns progress-specific information:
- Progress percentage
- Completed vs total exercises
- Estimated remaining time
- Current mode description

### 3. Session Language
**GET** `/session/{user_id}/{room_name}/language`

Returns language information:
- Current selected language
- Language confirmation status
- Available language options

## Frontend Integration

### Hooks
- `useSessionState()` - Complete session state
- `useSessionProgress()` - Progress tracking
- `useSessionLanguage()` - Language information

### Components Updated
- `SessionProgress` - Now shows real backend progress
- `CognitiveHeader` - Displays actual language and mode
- `CognitiveSessionView` - Generates user ID and room name

## Running the Session API

### 1. Install Dependencies
```bash
cd backend
pip install fastapi uvicorn pydantic
```

### 2. Start the API Server
```bash
cd backend
python start_session_api.py
```

The API will be available at:
- **API**: http://localhost:8001
- **Docs**: http://localhost:8001/docs

### 3. Environment Configuration
Add to `frontend/.env.local`:
```
NEXT_PUBLIC_SESSION_API_URL=http://localhost:8001
```

## Data Flow

1. **Frontend** generates unique `user_id` and `room_name`
2. **Session API** receives requests with these identifiers
3. **Cognitive Engine** manages session state in memory
4. **Frontend** polls API every 3-10 seconds for updates
5. **Components** update UI based on real backend state

## Session State Mapping

### Progress Calculation
- **Language Selection**: 0-15%
- **Memory Check-in**: 15-35%
- **Cognitive Exercise**: 35-70%
- **Emotional Support**: 70-85%
- **Daily Summary**: 85-100%

### Mode Descriptions
- `language_selection` → "Language Selection"
- `memory_check_in` → "Memory Check-in"
- `cognitive_exercise` → "Cognitive Exercise"
- `emotional_support` → "Emotional Support"
- `daily_summary` → "Session Summary"

## Error Handling

### Frontend
- Graceful fallback to default values
- Loading states during API calls
- Error messages for failed requests
- Automatic retry with exponential backoff

### Backend
- CORS enabled for frontend domains
- Comprehensive error logging
- HTTP status codes for different error types
- Session creation if not found

## Security Considerations

### CORS Configuration
```python
allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"]
```

### User ID Generation
- Stored in localStorage for consistency
- Includes timestamp and random string
- No personal information exposed

## Monitoring & Debugging

### API Health Check
```bash
curl http://localhost:8001/health
```

### Session State Check
```bash
curl http://localhost:8001/session/user_123/room_456/state
```

### Logs
- Session API logs to console
- Cognitive Engine logs session metadata
- Frontend logs API errors to browser console

## Future Enhancements

1. **WebSocket Support** - Real-time updates instead of polling
2. **Authentication** - Secure user sessions
3. **Persistence** - Database storage for session history
4. **Analytics** - Session performance metrics
5. **Caching** - Redis for improved performance