"""
Data Persistence Layer - Handles session storage and retrieval
"""
import json
import os
import logging
import sys
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any

# Add the src directory to Python path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from cognitive_session import CognitiveSession

logger = logging.getLogger("data_persistence")


class DataPersistence:
    """Handles session data storage and retrieval"""
    
    def __init__(self, data_dir: str = "data"):
        self.data_dir = data_dir
        self.sessions_file = os.path.join(data_dir, "sessions.json")
        self.users_file = os.path.join(data_dir, "users.json")
        self.trends_file = os.path.join(data_dir, "trends.json")
        
        # Create data directory if it doesn't exist
        os.makedirs(data_dir, exist_ok=True)
        
        # Initialize files if they don't exist
        self._initialize_files()

    def _initialize_files(self):
        """Initialize data files if they don't exist"""
        for file_path in [self.sessions_file, self.users_file, self.trends_file]:
            if not os.path.exists(file_path):
                with open(file_path, 'w') as f:
                    json.dump({}, f)

    def save_session(self, session: CognitiveSession) -> bool:
        """Save session data"""
        try:
            # Load existing sessions
            sessions_data = self._load_json(self.sessions_file)
            
            # Add current session
            sessions_data[session.session_id] = session.to_dict()
            
            # Save back to file
            self._save_json(self.sessions_file, sessions_data)
            
            # Update user profile
            self._update_user_profile(session)
            
            # Update trends
            self._update_trends(session)
            
            logger.info(f"Session {session.session_id} saved successfully")
            return True
            
        except Exception as e:
            logger.error(f"Failed to save session: {e}")
            return False

    def load_session(self, session_id: str) -> Optional[CognitiveSession]:
        """Load session by ID"""
        try:
            sessions_data = self._load_json(self.sessions_file)
            
            if session_id in sessions_data:
                session_dict = sessions_data[session_id]
                return CognitiveSession.from_dict(session_dict)
            
            return None
            
        except Exception as e:
            logger.error(f"Failed to load session {session_id}: {e}")
            return None

    def get_user_sessions(self, user_id: str, days: int = 30) -> List[Dict[str, Any]]:
        """Get recent sessions for a user"""
        try:
            sessions_data = self._load_json(self.sessions_file)
            user_sessions = []
            
            cutoff_date = datetime.now() - timedelta(days=days)
            
            for session_id, session_dict in sessions_data.items():
                if session_dict.get("user_id") == user_id:
                    session_date = datetime.fromisoformat(session_dict.get("start_time", ""))
                    if session_date >= cutoff_date:
                        user_sessions.append(session_dict)
            
            # Sort by date (newest first)
            user_sessions.sort(key=lambda x: x.get("start_time", ""), reverse=True)
            
            return user_sessions
            
        except Exception as e:
            logger.error(f"Failed to get user sessions for {user_id}: {e}")
            return []

    def get_user_profile(self, user_id: str) -> Dict[str, Any]:
        """Get user profile with aggregated statistics"""
        try:
            users_data = self._load_json(self.users_file)
            
            if user_id in users_data:
                return users_data[user_id]
            
            # Create new user profile
            new_profile = {
                "user_id": user_id,
                "created_at": datetime.now().isoformat(),
                "total_sessions": 0,
                "total_exercises": 0,
                "average_score": 0.0,
                "preferred_language": "en-US",
                "current_difficulty": "easy",
                "last_session_date": None,
                "session_streak": 0
            }
            
            users_data[user_id] = new_profile
            self._save_json(self.users_file, users_data)
            
            return new_profile
            
        except Exception as e:
            logger.error(f"Failed to get user profile for {user_id}: {e}")
            return {}

    def _update_user_profile(self, session: CognitiveSession):
        """Update user profile with session data"""
        try:
            users_data = self._load_json(self.users_file)
            
            user_id = session.user_id
            profile = users_data.get(user_id, {})
            
            # Update profile statistics
            profile["user_id"] = user_id
            profile["total_sessions"] = profile.get("total_sessions", 0) + 1
            profile["total_exercises"] = profile.get("total_exercises", 0) + session.exercise_count
            profile["preferred_language"] = session.language
            profile["current_difficulty"] = session.current_difficulty
            profile["last_session_date"] = datetime.now().isoformat()
            
            # Calculate average score
            current_score = session.get_current_session_score()
            total_sessions = profile["total_sessions"]
            old_avg = profile.get("average_score", 0.0)
            
            # Weighted average
            new_avg = ((old_avg * (total_sessions - 1)) + current_score) / total_sessions
            profile["average_score"] = new_avg
            
            # Update session streak
            profile["session_streak"] = self._calculate_session_streak(user_id)
            
            users_data[user_id] = profile
            self._save_json(self.users_file, users_data)
            
        except Exception as e:
            logger.error(f"Failed to update user profile: {e}")

    def _update_trends(self, session: CognitiveSession):
        """Update trend data"""
        try:
            trends_data = self._load_json(self.trends_file)
            
            user_id = session.user_id
            if user_id not in trends_data:
                trends_data[user_id] = {
                    "daily_scores": [],
                    "weekly_averages": [],
                    "exercise_counts": [],
                    "response_times": []
                }
            
            user_trends = trends_data[user_id]
            
            # Add daily score
            today = datetime.now().strftime("%Y-%m-%d")
            daily_score = {
                "date": today,
                "score": session.get_current_session_score(),
                "exercise_count": session.exercise_count,
                "session_duration": session.session_duration_minutes
            }
            
            user_trends["daily_scores"].append(daily_score)
            
            # Keep only last 90 days
            cutoff_date = (datetime.now() - timedelta(days=90)).strftime("%Y-%m-%d")
            user_trends["daily_scores"] = [
                score for score in user_trends["daily_scores"]
                if score["date"] >= cutoff_date
            ]
            
            trends_data[user_id] = user_trends
            self._save_json(self.trends_file, trends_data)
            
        except Exception as e:
            logger.error(f"Failed to update trends: {e}")

    def get_user_trends(self, user_id: str, days: int = 30) -> Dict[str, Any]:
        """Get trend analysis for user"""
        try:
            trends_data = self._load_json(self.trends_file)
            
            if user_id not in trends_data:
                return {"status": "no_data"}
            
            user_trends = trends_data[user_id]
            daily_scores = user_trends.get("daily_scores", [])
            
            if not daily_scores:
                return {"status": "no_data"}
            
            # Filter by date range
            cutoff_date = (datetime.now() - timedelta(days=days)).strftime("%Y-%m-%d")
            recent_scores = [
                score for score in daily_scores
                if score["date"] >= cutoff_date
            ]
            
            if not recent_scores:
                return {"status": "no_recent_data"}
            
            # Calculate trends
            scores = [s["score"] for s in recent_scores]
            exercise_counts = [s["exercise_count"] for s in recent_scores]
            
            avg_score = sum(scores) / len(scores)
            avg_exercises = sum(exercise_counts) / len(exercise_counts)
            
            # Calculate trend direction
            if len(scores) >= 3:
                recent_avg = sum(scores[-3:]) / 3
                older_avg = sum(scores[:-3]) / max(1, len(scores) - 3) if len(scores) > 3 else recent_avg
                
                if recent_avg > older_avg + 5:
                    trend_direction = "improving"
                elif recent_avg < older_avg - 5:
                    trend_direction = "declining"
                else:
                    trend_direction = "stable"
            else:
                trend_direction = "stable"
            
            return {
                "status": "success",
                "average_score": avg_score,
                "average_exercises": avg_exercises,
                "trend_direction": trend_direction,
                "session_count": len(recent_scores),
                "score_range": {"min": min(scores), "max": max(scores)},
                "recent_scores": scores[-7:]  # Last 7 sessions
            }
            
        except Exception as e:
            logger.error(f"Failed to get user trends for {user_id}: {e}")
            return {"status": "error"}

    def _calculate_session_streak(self, user_id: str) -> int:
        """Calculate consecutive session streak"""
        try:
            sessions = self.get_user_sessions(user_id, days=30)
            
            if not sessions:
                return 0
            
            # Count consecutive days with sessions
            streak = 0
            current_date = datetime.now().date()
            
            for session in sessions:
                session_date = datetime.fromisoformat(session["start_time"]).date()
                
                if session_date == current_date or session_date == current_date - timedelta(days=streak):
                    streak += 1
                    current_date = session_date - timedelta(days=1)
                else:
                    break
            
            return streak
            
        except Exception as e:
            logger.error(f"Failed to calculate session streak: {e}")
            return 0

    def _load_json(self, file_path: str) -> Dict[str, Any]:
        """Load JSON data from file"""
        try:
            with open(file_path, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return {}

    def _save_json(self, file_path: str, data: Dict[str, Any]):
        """Save JSON data to file"""
        with open(file_path, 'w') as f:
            json.dump(data, f, indent=2, default=str)

    def cleanup_old_data(self, days: int = 90):
        """Clean up old session data"""
        try:
            cutoff_date = datetime.now() - timedelta(days=days)
            
            # Clean sessions
            sessions_data = self._load_json(self.sessions_file)
            cleaned_sessions = {}
            
            for session_id, session_dict in sessions_data.items():
                session_date = datetime.fromisoformat(session_dict.get("start_time", ""))
                if session_date >= cutoff_date:
                    cleaned_sessions[session_id] = session_dict
            
            self._save_json(self.sessions_file, cleaned_sessions)
            
            logger.info(f"Cleaned up {len(sessions_data) - len(cleaned_sessions)} old sessions")
            
        except Exception as e:
            logger.error(f"Failed to cleanup old data: {e}")

    def export_user_data(self, user_id: str) -> Dict[str, Any]:
        """Export all user data for backup or analysis"""
        try:
            return {
                "profile": self.get_user_profile(user_id),
                "sessions": self.get_user_sessions(user_id, days=365),
                "trends": self.get_user_trends(user_id, days=365),
                "export_date": datetime.now().isoformat()
            }
        except Exception as e:
            logger.error(f"Failed to export user data: {e}")
            return {}