"""
Session API - Provides session state information to frontend
"""
import logging
from typing import Dict, Any, Optional
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from cognitive_engine import CognitiveEngine

logger = logging.getLogger("session_api")

# Initialize FastAPI app
app = FastAPI(title="Cognitive Companion Session API", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],  # Frontend URLs
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize cognitive engine
cognitive_engine = CognitiveEngine()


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


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "session_api"}


@app.get("/session/{user_id}/{room_name}/state", response_model=SessionStateResponse)
async def get_session_state(user_id: str, room_name: str):
    """Get current session state"""
    try:
        session_key = f"{user_id}_{room_name}"
        
        if session_key not in cognitive_engine.active_sessions:
            # Try to get or create session
            session = cognitive_engine.get_or_create_session(user_id, room_name)
        else:
            session = cognitive_engine.active_sessions[session_key]
        
        # Calculate progress percentage based on mode and step
        progress_percentage = _calculate_progress_percentage(session.current_mode.value, session.current_step.value)
        
        # Get mode and step descriptions
        mode_description = _get_mode_description(session.current_mode.value)
        step_description = _get_step_description(session.current_step.value)
        
        return SessionStateResponse(
            session_id=session.session_id,
            user_id=session.user_id,
            current_mode=session.current_mode.value,
            current_step=session.current_step.value,
            language=session.language,
            language_confirmed=session.language_confirmed,
            exercise_count=session.exercise_count,
            session_score=session.get_current_session_score(),
            difficulty=session.current_difficulty,
            session_duration_minutes=session.session_duration_minutes,
            progress_percentage=progress_percentage,
            mode_description=mode_description,
            step_description=step_description
        )
        
    except Exception as e:
        logger.error(f"Error getting session state: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/session/{user_id}/{room_name}/progress", response_model=SessionProgressResponse)
async def get_session_progress(user_id: str, room_name: str):
    """Get session progress information"""
    try:
        session_key = f"{user_id}_{room_name}"
        
        if session_key not in cognitive_engine.active_sessions:
            session = cognitive_engine.get_or_create_session(user_id, room_name)
        else:
            session = cognitive_engine.active_sessions[session_key]
        
        # Calculate progress and estimates
        progress_percentage = _calculate_progress_percentage(session.current_mode.value, session.current_step.value)
        total_exercises = _get_total_exercises_for_session()
        completed_exercises = session.exercise_count
        estimated_remaining = _estimate_remaining_time(session.current_mode.value, session.current_step.value)
        
        return SessionProgressResponse(
            current_mode=session.current_mode.value,
            current_step=session.current_step.value,
            progress_percentage=progress_percentage,
            total_exercises=total_exercises,
            completed_exercises=completed_exercises,
            estimated_remaining_minutes=estimated_remaining,
            mode_description=_get_mode_description(session.current_mode.value)
        )
        
    except Exception as e:
        logger.error(f"Error getting session progress: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/session/{user_id}/{room_name}/language")
async def get_session_language(user_id: str, room_name: str):
    """Get current session language"""
    try:
        session_key = f"{user_id}_{room_name}"
        
        if session_key not in cognitive_engine.active_sessions:
            session = cognitive_engine.get_or_create_session(user_id, room_name)
        else:
            session = cognitive_engine.active_sessions[session_key]
        
        return {
            "language": session.language,
            "language_confirmed": session.language_confirmed,
            "available_languages": _get_available_languages()
        }
        
    except Exception as e:
        logger.error(f"Error getting session language: {e}")
        raise HTTPException(status_code=500, detail=str(e))


def _calculate_progress_percentage(mode: str, step: str) -> float:
    """Calculate session progress percentage based on mode and step"""
    
    # Define the typical session flow and assign progress values
    progress_map = {
        # Language Selection (0-15%)
        "language_selection": {
            "greeting": 5.0,
            "language_prompt": 10.0,
            "language_confirm": 15.0
        },
        # Memory Check-in (15-35%)
        "memory_check_in": {
            "memory_intro": 20.0,
            "memory_words": 25.0,
            "memory_distraction": 30.0,
            "memory_recall": 32.0,
            "memory_feedback": 35.0
        },
        # Cognitive Exercise (35-70%)
        "cognitive_exercise": {
            "exercise_intro": 40.0,
            "exercise_instruction": 45.0,
            "exercise_execution": 60.0,
            "exercise_evaluation": 70.0
        },
        # Emotional Support (70-85%)
        "emotional_support": {
            "mood_check": 75.0,
            "mood_response": 80.0,
            "mood_support": 85.0
        },
        # Daily Summary (85-100%)
        "daily_summary": {
            "summary_generation": 90.0,
            "summary_delivery": 95.0,
            "session_end": 100.0
        }
    }
    
    return progress_map.get(mode, {}).get(step, 0.0)


def _get_mode_description(mode: str) -> str:
    """Get human-readable mode description"""
    descriptions = {
        "language_selection": "Language Selection",
        "memory_check_in": "Memory Check-in",
        "cognitive_exercise": "Cognitive Exercise",
        "emotional_support": "Emotional Support",
        "knowledge_reinforcement": "Knowledge Reinforcement",
        "daily_summary": "Session Summary"
    }
    return descriptions.get(mode, mode.replace("_", " ").title())


def _get_step_description(step: str) -> str:
    """Get human-readable step description"""
    descriptions = {
        "greeting": "Welcome",
        "language_prompt": "Choosing Language",
        "language_confirm": "Confirming Language",
        "memory_intro": "Memory Introduction",
        "memory_words": "Learning Words",
        "memory_distraction": "Brief Activity",
        "memory_recall": "Recalling Words",
        "memory_feedback": "Memory Feedback",
        "exercise_intro": "Exercise Introduction",
        "exercise_instruction": "Exercise Instructions",
        "exercise_execution": "Doing Exercise",
        "exercise_evaluation": "Exercise Review",
        "mood_check": "Mood Check",
        "mood_response": "Mood Discussion",
        "mood_support": "Emotional Support",
        "summary_generation": "Preparing Summary",
        "summary_delivery": "Session Summary",
        "session_end": "Session Complete"
    }
    return descriptions.get(step, step.replace("_", " ").title())


def _get_total_exercises_for_session() -> int:
    """Get typical total number of exercises in a session"""
    return 5  # Typical session has 5 exercises


def _estimate_remaining_time(mode: str, step: str) -> int:
    """Estimate remaining time in minutes based on current mode and step"""
    progress = _calculate_progress_percentage(mode, step)
    
    # Typical session is 15-20 minutes
    total_session_minutes = 18
    remaining_percentage = (100 - progress) / 100
    
    return int(total_session_minutes * remaining_percentage)


def _get_available_languages() -> list:
    """Get list of available languages"""
    return [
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


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)