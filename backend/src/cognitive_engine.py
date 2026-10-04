"""
Cognitive Engine - Orchestrates all components and generates responses
Main integration layer that connects all cognitive components
"""
import logging
import time
import sys
import os
from typing import Dict, Any, Tuple, Optional, List

# Add the src directory to Python path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from cognitive_session import CognitiveSession, CognitiveMode, ModeStep
from mode_controller import ModeController
from scoring_engine import ScoringEngine
from data_persistence import DataPersistence
from cognitive_exercises import CognitiveExerciseManager
from multilingual_exercises import MultilingualExerciseManager

logger = logging.getLogger("cognitive_engine")


class CognitiveEngine:
    """Main orchestrator for cognitive companion functionality"""
    
    def __init__(self):
        self.mode_controller = ModeController()
        self.scoring_engine = ScoringEngine()
        self.data_persistence = DataPersistence()
        self.exercise_manager = CognitiveExerciseManager()
        self.multilingual_manager = MultilingualExerciseManager()
        
        # Active sessions (in-memory cache)
        self.active_sessions: Dict[str, CognitiveSession] = {}
        
        logger.info("Cognitive Engine initialized")

    def get_or_create_session(self, user_id: str, room_name: str) -> CognitiveSession:
        """Get existing session or create new one"""
        session_key = f"{user_id}_{room_name}"
        
        if session_key in self.active_sessions:
            session = self.active_sessions[session_key]
            logger.info(f"Retrieved existing session: {session.session_id}")
        else:
            # Try to load recent session from persistence
            user_sessions = self.data_persistence.get_user_sessions(user_id, days=1)
            
            if user_sessions:
                # Load most recent session if it's from today
                latest_session_dict = user_sessions[0]
                session = CognitiveSession.from_dict(latest_session_dict)
                logger.info(f"Loaded recent session: {session.session_id}")
            else:
                # Create new session
                session = CognitiveSession(user_id=user_id)
                logger.info(f"Created new session: {session.session_id}")
            
            self.active_sessions[session_key] = session
        
        return session

    def process_user_input(self, user_id: str, room_name: str, user_input: str) -> Tuple[str, Dict[str, Any]]:
        """
        Main processing function - handles user input and generates response
        Returns: (response_text, session_metadata)
        """
        start_time = time.time()
        
        # Get or create session
        session = self.get_or_create_session(user_id, room_name)
        session.update_interaction_time()
        
        # Observe patterns in user behavior
        response_time = time.time() - start_time
        session.observe_pattern(user_input, response_time)
        
        # Check for safety concerns first
        safety_response = self.mode_controller.enforce_safety(session, user_input)
        if safety_response:
            return safety_response, self._get_session_metadata(session)
        
        # Handle the conversation based on current mode and step
        response_text = self._handle_conversation_flow(session, user_input)
        
        # Save session state
        self.data_persistence.save_session(session)
        
        # Prepare metadata
        metadata = self._get_session_metadata(session)
        
        logger.info(f"Processed input for session {session.session_id}: {len(user_input)} chars -> {len(response_text)} chars")
        
        return response_text, metadata

    def _handle_conversation_flow(self, session: CognitiveSession, user_input: str) -> str:
        """Handle conversation flow based on current mode and step"""
        
        # Special handling for exercise evaluation steps
        if self._is_evaluation_step(session):
            return self._handle_exercise_evaluation(session, user_input)
        
        # Get next prompt from mode controller
        prompt, should_wait = self.mode_controller.get_next_prompt(session, user_input)
        
        # Check if we need to adjust difficulty
        new_difficulty = session.get_difficulty_adjustment()
        if new_difficulty != session.current_difficulty:
            session.current_difficulty = new_difficulty
            logger.info(f"Adjusted difficulty to: {new_difficulty}")
        
        # Check for fatigue
        if session.detect_fatigue() and not session.fatigue_detected:
            session.fatigue_detected = True
            prompt = "I notice you might be getting tired. That's perfectly normal. " + prompt
        
        return prompt

    def _is_evaluation_step(self, session: CognitiveSession) -> bool:
        """Check if current step requires exercise evaluation"""
        evaluation_steps = [
            ModeStep.MEMORY_FEEDBACK,
            ModeStep.EXERCISE_EVALUATION
        ]
        return session.current_step in evaluation_steps

    def _handle_exercise_evaluation(self, session: CognitiveSession, user_input: str) -> str:
        """Handle exercise evaluation and scoring"""
        
        if session.current_step == ModeStep.MEMORY_FEEDBACK:
            # Evaluate memory recall
            result = self.scoring_engine.evaluate_memory_recall(session, user_input)
            encouragement = self.scoring_engine.generate_encouragement(result)
            
            # Transition to next mode
            next_prompt, _ = self.mode_controller._transition_to_next_mode(session)
            
            return f"{encouragement} {next_prompt}"
        
        elif session.current_step == ModeStep.EXERCISE_EVALUATION:
            # Evaluate based on exercise type
            exercise_type = session.current_exercise_data.get("type", "")
            
            if exercise_type == "category_naming":
                result = self.scoring_engine.evaluate_category_naming(session, user_input)
            elif exercise_type == "reasoning":
                result = self.scoring_engine.evaluate_reasoning(session, user_input)
            else:
                # Default evaluation
                result = self.scoring_engine.evaluate_category_naming(session, user_input)
            
            encouragement = self.scoring_engine.generate_encouragement(result)
            
            # Transition to next mode
            next_prompt, _ = self.mode_controller._transition_to_next_mode(session)
            
            return f"{encouragement} {next_prompt}"
        
        return "Let's continue with our exercises."

    def _get_session_metadata(self, session: CognitiveSession) -> Dict[str, Any]:
        """Generate session metadata for logging and analysis"""
        return {
            "session_id": session.session_id,
            "user_id": session.user_id,
            "current_mode": session.current_mode.value,
            "current_step": session.current_step.value,
            "language": session.language,
            "exercise_count": session.exercise_count,
            "session_score": session.get_current_session_score(),
            "difficulty": session.current_difficulty,
            "session_duration": session.session_duration_minutes,
            "fatigue_detected": session.fatigue_detected,
            "distress_detected": session.distress_detected,
            "pattern_summary": session.get_pattern_summary()
        }

    def get_session_summary(self, user_id: str, room_name: str) -> Dict[str, Any]:
        """Generate comprehensive session summary"""
        session_key = f"{user_id}_{room_name}"
        
        if session_key not in self.active_sessions:
            return {"error": "No active session found"}
        
        session = self.active_sessions[session_key]
        
        # Get user trends
        trends = self.data_persistence.get_user_trends(user_id, days=30)
        
        # Generate summary
        summary = {
            "session_info": {
                "session_id": session.session_id,
                "duration_minutes": session.session_duration_minutes,
                "exercises_completed": session.exercise_count,
                "language": session.language,
                "difficulty": session.current_difficulty
            },
            "performance": {
                "session_score": session.get_current_session_score(),
                "category": self.scoring_engine.get_session_category(session.get_current_session_score()),
                "exercise_scores": [r.score for r in session.exercise_history],
                "average_response_time": session.get_average_response_time()
            },
            "observations": session.get_pattern_summary(),
            "trends": trends,
            "recommendations": self._generate_recommendations(session, trends)
        }
        
        return summary

    def _generate_recommendations(self, session: CognitiveSession, trends: Dict[str, Any]) -> List[str]:
        """Generate personalized recommendations"""
        recommendations = []
        
        # Performance-based recommendations
        current_score = session.get_current_session_score()
        
        if current_score >= 80:
            recommendations.append("Excellent performance! Consider trying more challenging exercises.")
        elif current_score >= 60:
            recommendations.append("Good work! Keep practicing regularly to maintain progress.")
        else:
            recommendations.append("Keep practicing! Consider shorter, more frequent sessions.")
        
        # Fatigue-based recommendations
        if session.fatigue_detected:
            recommendations.append("Take breaks between exercises to avoid mental fatigue.")
        
        # Trend-based recommendations
        if trends.get("status") == "success":
            trend_direction = trends.get("trend_direction", "stable")
            
            if trend_direction == "improving":
                recommendations.append("Great progress! Your performance is improving over time.")
            elif trend_direction == "declining":
                recommendations.append("Consider adjusting exercise difficulty or session frequency.")
        
        # Session frequency recommendations
        user_profile = self.data_persistence.get_user_profile(session.user_id)
        streak = user_profile.get("session_streak", 0)
        
        if streak >= 7:
            recommendations.append("Amazing consistency! You've maintained a great practice streak.")
        elif streak >= 3:
            recommendations.append("Good consistency! Try to maintain your practice routine.")
        else:
            recommendations.append("Try to practice regularly - even short sessions help!")
        
        return recommendations

    def get_user_dashboard(self, user_id: str) -> Dict[str, Any]:
        """Generate user dashboard data"""
        try:
            profile = self.data_persistence.get_user_profile(user_id)
            trends = self.data_persistence.get_user_trends(user_id, days=30)
            recent_sessions = self.data_persistence.get_user_sessions(user_id, days=7)
            
            dashboard = {
                "user_profile": profile,
                "performance_trends": trends,
                "recent_activity": {
                    "sessions_this_week": len(recent_sessions),
                    "total_exercises": sum(s.get("exercise_count", 0) for s in recent_sessions),
                    "average_score": sum(s.get("session_scores", [0])[-1] if s.get("session_scores") else 0 for s in recent_sessions) / max(1, len(recent_sessions)) * 100
                },
                "achievements": self._calculate_achievements(profile, trends),
                "next_goals": self._suggest_goals(profile, trends)
            }
            
            return dashboard
            
        except Exception as e:
            logger.error(f"Failed to generate dashboard for {user_id}: {e}")
            return {"error": "Failed to generate dashboard"}

    def _calculate_achievements(self, profile: Dict[str, Any], trends: Dict[str, Any]) -> List[Dict[str, str]]:
        """Calculate user achievements"""
        achievements = []
        
        total_sessions = profile.get("total_sessions", 0)
        streak = profile.get("session_streak", 0)
        avg_score = profile.get("average_score", 0)
        
        # Session milestones
        if total_sessions >= 50:
            achievements.append({"title": "Dedicated Learner", "description": "Completed 50+ sessions"})
        elif total_sessions >= 20:
            achievements.append({"title": "Regular Practitioner", "description": "Completed 20+ sessions"})
        elif total_sessions >= 5:
            achievements.append({"title": "Getting Started", "description": "Completed 5+ sessions"})
        
        # Streak achievements
        if streak >= 14:
            achievements.append({"title": "Two Week Streak", "description": "14 consecutive days of practice"})
        elif streak >= 7:
            achievements.append({"title": "One Week Streak", "description": "7 consecutive days of practice"})
        
        # Performance achievements
        if avg_score >= 90:
            achievements.append({"title": "Excellence", "description": "Maintaining 90+ average score"})
        elif avg_score >= 80:
            achievements.append({"title": "High Performer", "description": "Maintaining 80+ average score"})
        
        return achievements

    def _suggest_goals(self, profile: Dict[str, Any], trends: Dict[str, Any]) -> List[str]:
        """Suggest next goals for the user"""
        goals = []
        
        total_sessions = profile.get("total_sessions", 0)
        streak = profile.get("session_streak", 0)
        avg_score = profile.get("average_score", 0)
        
        # Session goals
        if total_sessions < 10:
            goals.append("Complete 10 total sessions")
        elif total_sessions < 25:
            goals.append("Reach 25 total sessions")
        
        # Streak goals
        if streak < 3:
            goals.append("Build a 3-day practice streak")
        elif streak < 7:
            goals.append("Achieve a 7-day practice streak")
        
        # Performance goals
        if avg_score < 70:
            goals.append("Improve average score to 70%")
        elif avg_score < 85:
            goals.append("Reach 85% average score")
        
        return goals

    def cleanup_inactive_sessions(self, hours: int = 24):
        """Clean up inactive sessions from memory"""
        current_time = time.time()
        inactive_sessions = []
        
        for session_key, session in self.active_sessions.items():
            last_interaction = session.last_interaction_time.timestamp()
            if (current_time - last_interaction) > (hours * 3600):
                inactive_sessions.append(session_key)
        
        for session_key in inactive_sessions:
            # Save session before removing
            session = self.active_sessions[session_key]
            self.data_persistence.save_session(session)
            del self.active_sessions[session_key]
            
        logger.info(f"Cleaned up {len(inactive_sessions)} inactive sessions")

    def get_system_stats(self) -> Dict[str, Any]:
        """Get system-wide statistics"""
        try:
            # Count active sessions
            active_session_count = len(self.active_sessions)
            
            # Get total users (this would need to be implemented in data_persistence)
            # For now, return basic stats
            
            return {
                "active_sessions": active_session_count,
                "system_status": "healthy",
                "uptime_hours": 0,  # Would need to track this
                "total_interactions": 0  # Would need to track this
            }
            
        except Exception as e:
            logger.error(f"Failed to get system stats: {e}")
            return {"error": "Failed to get system stats"}