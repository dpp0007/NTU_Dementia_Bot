"""
Cognitive Session State Management
Maintains conversation state and user progress across interactions
"""
import time
import uuid
from datetime import datetime
from typing import Dict, List, Optional, Any
from enum import Enum
from dataclasses import dataclass, field


class CognitiveMode(Enum):
    LANGUAGE_SELECTION = "language_selection"
    MEMORY_CHECK_IN = "memory_check_in"
    COGNITIVE_EXERCISE = "cognitive_exercise"
    EMOTIONAL_SUPPORT = "emotional_support"
    KNOWLEDGE_REINFORCEMENT = "knowledge_reinforcement"
    DAILY_SUMMARY = "daily_summary"


class ModeStep(Enum):
    # Language Selection Steps
    GREETING = "greeting"
    LANGUAGE_PROMPT = "language_prompt"
    LANGUAGE_CONFIRM = "language_confirm"
    
    # Memory Check Steps
    MEMORY_INTRO = "memory_intro"
    MEMORY_WORDS = "memory_words"
    MEMORY_DISTRACTION = "memory_distraction"
    MEMORY_RECALL = "memory_recall"
    MEMORY_FEEDBACK = "memory_feedback"
    
    # Cognitive Exercise Steps
    EXERCISE_INTRO = "exercise_intro"
    EXERCISE_INSTRUCTION = "exercise_instruction"
    EXERCISE_EXECUTION = "exercise_execution"
    EXERCISE_EVALUATION = "exercise_evaluation"
    
    # Emotional Support Steps
    MOOD_CHECK = "mood_check"
    MOOD_RESPONSE = "mood_response"
    MOOD_SUPPORT = "mood_support"
    
    # Summary Steps
    SUMMARY_GENERATION = "summary_generation"
    SUMMARY_DELIVERY = "summary_delivery"
    SESSION_END = "session_end"


@dataclass
class ExerciseResult:
    exercise_type: str
    difficulty: str
    score: float
    max_score: float
    response_time: float
    user_response: str
    expected_response: str
    timestamp: datetime
    completed: bool = True


@dataclass
class MoodEntry:
    timestamp: datetime
    mood_level: int  # 1-5 scale
    mood_description: str
    user_input: str


class CognitiveSession:
    """Manages session state and user progress"""
    
    def __init__(self, user_id: Optional[str] = None):
        # Session Identity
        self.session_id = str(uuid.uuid4())
        self.user_id = user_id or f"user_{int(time.time())}"
        self.start_time = datetime.now()
        self.last_interaction_time = datetime.now()
        
        # Conversation State
        self.current_mode = CognitiveMode.LANGUAGE_SELECTION
        self.current_step = ModeStep.GREETING
        self.language = "en-US"  # Default to English
        self.language_confirmed = False
        
        # Exercise State
        self.current_exercise_data: Dict[str, Any] = {}
        self.exercise_history: List[ExerciseResult] = []
        self.current_difficulty = "easy"
        
        # Performance Tracking
        self.session_scores: List[float] = []
        self.response_times: List[float] = []
        self.mood_entries: List[MoodEntry] = []
        
        # Pattern Observation (Non-diagnostic)
        self.response_length_trend: List[int] = []
        self.hesitation_count = 0
        self.repetition_count = 0
        self.confusion_indicators = 0
        
        # Session Management
        self.exercise_count = 0
        self.max_exercises_per_session = 5
        self.session_duration_minutes = 0
        self.fatigue_detected = False
        
        # Safety Flags
        self.distress_detected = False
        self.needs_escalation = False
        self.safety_concerns: List[str] = []

    def update_interaction_time(self):
        """Update last interaction timestamp"""
        current_time = datetime.now()
        self.response_times.append(
            (current_time - self.last_interaction_time).total_seconds()
        )
        self.last_interaction_time = current_time
        self.session_duration_minutes = (current_time - self.start_time).total_seconds() / 60

    def add_exercise_result(self, result: ExerciseResult):
        """Add exercise result and update performance metrics"""
        self.exercise_history.append(result)
        self.session_scores.append(result.score / result.max_score if result.max_score > 0 else 0)
        self.exercise_count += 1
        
        # Track response length for pattern observation
        self.response_length_trend.append(len(result.user_response.split()))

    def add_mood_entry(self, mood_level: int, description: str, user_input: str):
        """Add mood tracking entry"""
        self.mood_entries.append(MoodEntry(
            timestamp=datetime.now(),
            mood_level=mood_level,
            mood_description=description,
            user_input=user_input
        ))

    def get_current_session_score(self) -> float:
        """Calculate current session average score (0-100)"""
        if not self.session_scores:
            return 0.0
        return (sum(self.session_scores) / len(self.session_scores)) * 100

    def get_average_response_time(self) -> float:
        """Get average response time in seconds"""
        if not self.response_times:
            return 0.0
        return sum(self.response_times) / len(self.response_times)

    def detect_fatigue(self) -> bool:
        """Detect if user shows signs of cognitive fatigue"""
        # Simple fatigue detection based on session duration and performance
        if self.session_duration_minutes > 15:  # 15+ minutes
            return True
        
        if len(self.session_scores) >= 3:
            recent_scores = self.session_scores[-3:]
            if all(score < 0.5 for score in recent_scores):  # Declining performance
                return True
        
        if self.get_average_response_time() > 10:  # Very slow responses
            return True
            
        return False

    def should_end_session(self) -> bool:
        """Determine if session should end"""
        return (
            self.exercise_count >= self.max_exercises_per_session or
            self.session_duration_minutes > 20 or
            self.fatigue_detected or
            self.distress_detected
        )

    def get_difficulty_adjustment(self) -> str:
        """Determine if difficulty should be adjusted"""
        if len(self.session_scores) < 2:
            return self.current_difficulty
        
        recent_avg = sum(self.session_scores[-3:]) / min(3, len(self.session_scores))
        
        if recent_avg >= 0.8 and self.current_difficulty == "easy":
            return "medium"
        elif recent_avg >= 0.8 and self.current_difficulty == "medium":
            return "hard"
        elif recent_avg <= 0.4 and self.current_difficulty == "hard":
            return "medium"
        elif recent_avg <= 0.4 and self.current_difficulty == "medium":
            return "easy"
        
        return self.current_difficulty

    def observe_pattern(self, user_input: str, response_time: float):
        """Observe patterns in user behavior (non-diagnostic)"""
        # Track response characteristics
        word_count = len(user_input.split())
        self.response_length_trend.append(word_count)
        
        # Detect hesitation (long pauses)
        if response_time > 8:
            self.hesitation_count += 1
        
        # Detect confusion indicators (non-diagnostic)
        confusion_words = ["confused", "don't know", "forgot", "can't remember", "what", "huh"]
        if any(word in user_input.lower() for word in confusion_words):
            self.confusion_indicators += 1
        
        # Detect repetition
        if len(self.response_length_trend) >= 2:
            if user_input.lower().strip() == getattr(self, 'last_user_input', '').lower().strip():
                self.repetition_count += 1
        
        self.last_user_input = user_input

    def get_pattern_summary(self) -> Dict[str, Any]:
        """Get non-diagnostic pattern observations"""
        if len(self.response_length_trend) < 3:
            return {"status": "insufficient_data"}
        
        avg_length = sum(self.response_length_trend) / len(self.response_length_trend)
        recent_avg = sum(self.response_length_trend[-3:]) / 3
        
        return {
            "average_response_length": avg_length,
            "recent_response_length": recent_avg,
            "response_trend": "shorter" if recent_avg < avg_length * 0.8 else "stable",
            "hesitation_frequency": self.hesitation_count / max(1, len(self.response_times)),
            "confusion_indicators": self.confusion_indicators,
            "repetition_count": self.repetition_count,
            "session_engagement": "high" if avg_length > 5 else "moderate"
        }

    def to_dict(self) -> Dict[str, Any]:
        """Convert session to dictionary for persistence"""
        return {
            "session_id": self.session_id,
            "user_id": self.user_id,
            "start_time": self.start_time.isoformat(),
            "current_mode": self.current_mode.value,
            "current_step": self.current_step.value,
            "language": self.language,
            "exercise_count": self.exercise_count,
            "session_scores": self.session_scores,
            "response_times": self.response_times,
            "current_difficulty": self.current_difficulty,
            "session_duration_minutes": self.session_duration_minutes,
            "pattern_summary": self.get_pattern_summary()
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'CognitiveSession':
        """Create session from dictionary"""
        session = cls(user_id=data.get("user_id"))
        session.session_id = data.get("session_id", session.session_id)
        session.current_mode = CognitiveMode(data.get("current_mode", "language_selection"))
        session.current_step = ModeStep(data.get("current_step", "greeting"))
        session.language = data.get("language", "en")
        session.exercise_count = data.get("exercise_count", 0)
        session.session_scores = data.get("session_scores", [])
        session.response_times = data.get("response_times", [])
        session.current_difficulty = data.get("current_difficulty", "easy")
        return session