#!/usr/bin/env python3
"""
Simple Session API - Standalone server for session state management
Works independently without complex cognitive engine dependencies
"""
import logging
import time
import uuid
from datetime import datetime, timedelta
from typing import Dict, Any, Optional
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("simple_session_api")

# Initialize FastAPI app
app = FastAPI(title="Cognitive Companion Session API", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory session storage
sessions: Dict[str, Dict[str, Any]] = {}

# Available languages
AVAILABLE_LANGUAGES = [
    {"code": "en", "name": "English", "native_name": "English"},
    {"code": "hi", "name": "Hindi", "native_name": "हिंदी"},
    {"code": "ta", "name": "Tamil", "native_name": "தமிழ்"},
    {"code": "te", "name": "Telugu", "native_name": "తెలుగు"},
    {"code": "bn", "name": "Bengali", "native_name": "বাংলা"},
    {"code": "mr", "name": "Marathi", "native_name": "मराठी"},
    {"code": "gu", "name": "Gujarati", "native_name": "ગુજરાતી"},
    {"code": "kn", "name": "Kannada", "native_name": "ಕನ್ನಡ"},
    {"code": "ml", "name": "Malayalam", "native_name": "മലയാളം"},
    {"code": "pa", "name": "Punjabi", "native_name": "ਪੰਜਾਬੀ"}
]

# Session modes and their progression
SESSION_MODES = [
    {"id": "language_selection", "name": "Language Selection", "duration": 2},
    {"id": "memory_check_in", "name": "Memory Check-in", "duration": 5},
    {"id": "cognitive_exercise", "name": "Cognitive Exercise", "duration": 8},
    {"id": "emotional_support", "name": "Emotional Support", "duration": 3},
    {"id": "daily_summary", "name": "Session Summary", "duration": 2}
]

class SessionStateResponse(BaseModel):
    session_id: str
    user_id: str
    current_mode: str
    current_step: str
    language: str
    language_confirmed: bool
    exercise_count: int
    session_score: float
    difficulty: str
    session_duration_minutes: float
    progress_percentage: float
    mode_description: str
    step_description: str

class SessionProgressResponse(BaseModel):
    current_mode: str
    current_step: str
    progress_percentage: float
    total_exercises: int
    completed_exercises: int
    estimated_remaining_minutes: int
    mode_description: str

class SessionLanguageResponse(BaseModel):
    language: str
    language_confirmed: bool
    available_languages: list

def get_or_create_session(user_id: str, room_name: str) -> Dict[str, Any]:
    """Get existing session or create new one"""
    session_key = f"{user_id}_{room_name}"
    
    if session_key not in sessions:
        # Create new session
        sessions[session_key] = {
            "session_id": str(uuid.uuid4()),
            "user_id": user_id,
            "room_name": room_name,
            "start_time": datetime.now(),
            "last_update": datetime.now(),
            "current_mode": "language_selection",
            "current_step": "greeting",
            "language": "en",
            "language_confirmed": False,
            "exercise_count": 0,
            "session_score": 0.0,
            "difficulty": "easy",
            "mode_index": 0,
            "step_index": 0
        }
        logger.info(f"Created new session: {session_key}")
    
    return sessions[session_key]

def update_session_progress(session: Dict[str, Any]) -> None:
    """Simulate session progress over time"""
    now = datetime.now()
    session["last_update"] = now
    
    # Calculate session duration
    duration = (now - session["start_time"]).total_seconds() / 60
    session["session_duration_minutes"] = duration
    
    # Auto-progress through modes based on time
    mode_index = session["mode_index"]
    
    # Progress through modes every 30 seconds for demo
    if duration > (mode_index + 1) * 0.5:  # 30 seconds per mode
        if mode_index < len(SESSION_MODES) - 1:
            session["mode_index"] = mode_index + 1
            session["current_mode"] = SESSION_MODES[session["mode_index"]]["id"]
            session["exercise_count"] += 1
            
            # Update language confirmation after first mode
            if mode_index == 0:
                session["language_confirmed"] = True
            
            # Simulate score improvement
            session["session_score"] = min(100, session["session_score"] + 15 + (mode_index * 5))

def calculate_progress_percentage(session: Dict[str, Any]) -> float:
    """Calculate session progress percentage"""
    mode_index = session["mode_index"]
    total_modes = len(SESSION_MODES)
    
    # Base progress from completed modes
    base_progress = (mode_index / total_modes) * 100
    
    # Add progress within current mode based on time
    if mode_index < total_modes:
        duration = session["session_duration_minutes"]
        mode_start_time = mode_index * 0.5
        mode_duration = 0.5
        
        if duration > mode_start_time:
            within_mode_progress = min(1.0, (duration - mode_start_time) / mode_duration)
            within_mode_percentage = (within_mode_progress / total_modes) * 100
            base_progress += within_mode_percentage
    
    return min(100, base_progress)

def get_estimated_remaining_time(session: Dict[str, Any]) -> int:
    """Estimate remaining session time in minutes"""
    total_session_time = 20  # 20 minutes total
    elapsed = session["session_duration_minutes"]
    remaining = max(0, total_session_time - elapsed)
    return int(remaining)

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "simple_session_api", "sessions": len(sessions)}

@app.get("/session/{user_id}/{room_name}/state", response_model=SessionStateResponse)
async def get_session_state(user_id: str, room_name: str):
    """Get current session state"""
    try:
        session = get_or_create_session(user_id, room_name)
        update_session_progress(session)
        
        progress_percentage = calculate_progress_percentage(session)
        mode_name = SESSION_MODES[session["mode_index"]]["name"]
        
        return SessionStateResponse(
            session_id=session["session_id"],
            user_id=session["user_id"],
            current_mode=session["current_mode"],
            current_step=session["current_step"],
            language=session["language"],
            language_confirmed=session["language_confirmed"],
            exercise_count=session["exercise_count"],
            session_score=session["session_score"],
            difficulty=session["difficulty"],
            session_duration_minutes=session["session_duration_minutes"],
            progress_percentage=progress_percentage,
            mode_description=mode_name,
            step_description=f"Step {session['step_index'] + 1}"
        )
        
    except Exception as e:
        logger.error(f"Error getting session state: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/session/{user_id}/{room_name}/progress", response_model=SessionProgressResponse)
async def get_session_progress(user_id: str, room_name: str):
    """Get session progress information"""
    try:
        session = get_or_create_session(user_id, room_name)
        update_session_progress(session)
        
        progress_percentage = calculate_progress_percentage(session)
        mode_name = SESSION_MODES[session["mode_index"]]["name"]
        remaining_time = get_estimated_remaining_time(session)
        
        return SessionProgressResponse(
            current_mode=session["current_mode"],
            current_step=session["current_step"],
            progress_percentage=progress_percentage,
            total_exercises=5,
            completed_exercises=session["exercise_count"],
            estimated_remaining_minutes=remaining_time,
            mode_description=mode_name
        )
        
    except Exception as e:
        logger.error(f"Error getting session progress: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/session/{user_id}/{room_name}/language", response_model=SessionLanguageResponse)
async def get_session_language(user_id: str, room_name: str):
    """Get current session language"""
    try:
        session = get_or_create_session(user_id, room_name)
        
        return SessionLanguageResponse(
            language=session["language"],
            language_confirmed=session["language_confirmed"],
            available_languages=AVAILABLE_LANGUAGES
        )
        
    except Exception as e:
        logger.error(f"Error getting session language: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/session/{user_id}/{room_name}/language/{language_code}")
async def set_session_language(user_id: str, room_name: str, language_code: str):
    """Set session language"""
    try:
        session = get_or_create_session(user_id, room_name)
        
        # Validate language code
        valid_codes = [lang["code"] for lang in AVAILABLE_LANGUAGES]
        if language_code not in valid_codes:
            raise HTTPException(status_code=400, detail="Invalid language code")
        
        session["language"] = language_code
        session["language_confirmed"] = True
        
        return {"success": True, "language": language_code}
        
    except Exception as e:
        logger.error(f"Error setting session language: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/sessions")
async def list_sessions():
    """List all active sessions (for debugging)"""
    return {
        "total_sessions": len(sessions),
        "sessions": [
            {
                "session_key": key,
                "user_id": session["user_id"],
                "current_mode": session["current_mode"],
                "duration_minutes": session["session_duration_minutes"],
                "progress": calculate_progress_percentage(session)
            }
            for key, session in sessions.items()
        ]
    }

@app.delete("/session/{user_id}/{room_name}")
async def end_session(user_id: str, room_name: str):
    """End a session"""
    session_key = f"{user_id}_{room_name}"
    if session_key in sessions:
        del sessions[session_key]
        return {"success": True, "message": "Session ended"}
    else:
        raise HTTPException(status_code=404, detail="Session not found")

if __name__ == "__main__":
    import uvicorn
    
    print("🚀 Starting Simple Cognitive Companion Session API...")
    print("📡 API will be available at: http://localhost:8001")
    print("📖 API docs will be available at: http://localhost:8001/docs")
    print("🔍 Health check: http://localhost:8001/health")
    
    uvicorn.run(
        "simple_session_api:app",
        host="0.0.0.0",
        port=8001,
        reload=True,
        log_level="info"
    )