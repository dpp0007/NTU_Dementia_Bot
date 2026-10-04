"""
Scoring Engine - Computes performance metrics and tracks trends
"""
import time
import logging
import sys
import os
from typing import Dict, List, Any, Tuple
from datetime import datetime, timedelta

# Add the src directory to Python path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from cognitive_session import CognitiveSession, ExerciseResult

logger = logging.getLogger("scoring_engine")


class ScoringEngine:
    """Computes cognitive performance scores and tracks trends"""
    
    def __init__(self):
        self.scoring_weights = {
            "accuracy": 0.4,      # Correctness of response
            "response_time": 0.2,  # Speed of response
            "completeness": 0.2,   # How complete the response is
            "fluency": 0.1,       # Verbal fluency
            "engagement": 0.1     # Level of engagement
        }

    def evaluate_memory_recall(self, session: CognitiveSession, user_response: str) -> ExerciseResult:
        """Evaluate memory recall exercise"""
        exercise_data = session.current_exercise_data
        target_words = exercise_data.get("target_words", [])
        
        # Calculate accuracy
        accuracy_score = self._calculate_memory_accuracy(target_words, user_response)
        
        # Calculate response time score
        response_time = session.get_average_response_time()
        time_score = self._calculate_time_score(response_time, optimal_time=5.0)
        
        # Calculate completeness
        completeness_score = self._calculate_completeness(len(target_words), user_response)
        
        # Calculate fluency
        fluency_score = self._calculate_fluency(user_response)
        
        # Calculate engagement
        engagement_score = self._calculate_engagement(user_response)
        
        # Weighted final score
        final_score = (
            accuracy_score * self.scoring_weights["accuracy"] +
            time_score * self.scoring_weights["response_time"] +
            completeness_score * self.scoring_weights["completeness"] +
            fluency_score * self.scoring_weights["fluency"] +
            engagement_score * self.scoring_weights["engagement"]
        )
        
        result = ExerciseResult(
            exercise_type="memory_recall",
            difficulty=session.current_difficulty,
            score=final_score,
            max_score=1.0,
            response_time=response_time,
            user_response=user_response,
            expected_response=", ".join(target_words),
            timestamp=datetime.now()
        )
        
        session.add_exercise_result(result)
        logger.info(f"Memory recall scored: {final_score:.2f} (accuracy: {accuracy_score:.2f})")
        
        return result

    def evaluate_category_naming(self, session: CognitiveSession, user_response: str) -> ExerciseResult:
        """Evaluate category naming exercise (e.g., name 5 animals)"""
        # Extract items from response
        items = self._extract_items_from_response(user_response)
        target_count = 5
        
        # Calculate accuracy (number of valid items)
        accuracy_score = min(len(items) / target_count, 1.0)
        
        # Calculate response time score
        response_time = session.get_average_response_time()
        time_score = self._calculate_time_score(response_time, optimal_time=10.0)
        
        # Calculate fluency (items per minute)
        fluency_score = self._calculate_category_fluency(items, response_time)
        
        # Calculate engagement
        engagement_score = self._calculate_engagement(user_response)
        
        # Weighted final score
        final_score = (
            accuracy_score * 0.5 +
            time_score * 0.2 +
            fluency_score * 0.2 +
            engagement_score * 0.1
        )
        
        result = ExerciseResult(
            exercise_type="category_naming",
            difficulty=session.current_difficulty,
            score=final_score,
            max_score=1.0,
            response_time=response_time,
            user_response=user_response,
            expected_response=f"{target_count} items in category",
            timestamp=datetime.now()
        )
        
        session.add_exercise_result(result)
        logger.info(f"Category naming scored: {final_score:.2f} ({len(items)} items)")
        
        return result

    def evaluate_reasoning(self, session: CognitiveSession, user_response: str) -> ExerciseResult:
        """Evaluate reasoning question response"""
        exercise_data = session.current_exercise_data
        expected_answer = exercise_data.get("expected_answer", "").lower()
        
        # Calculate accuracy
        accuracy_score = self._calculate_reasoning_accuracy(expected_answer, user_response)
        
        # Calculate response time score
        response_time = session.get_average_response_time()
        time_score = self._calculate_time_score(response_time, optimal_time=3.0)
        
        # Calculate engagement
        engagement_score = self._calculate_engagement(user_response)
        
        # Weighted final score
        final_score = (
            accuracy_score * 0.6 +
            time_score * 0.3 +
            engagement_score * 0.1
        )
        
        result = ExerciseResult(
            exercise_type="reasoning",
            difficulty=session.current_difficulty,
            score=final_score,
            max_score=1.0,
            response_time=response_time,
            user_response=user_response,
            expected_response=expected_answer,
            timestamp=datetime.now()
        )
        
        session.add_exercise_result(result)
        logger.info(f"Reasoning scored: {final_score:.2f} (accuracy: {accuracy_score:.2f})")
        
        return result

    def _calculate_memory_accuracy(self, target_words: List[str], user_response: str) -> float:
        """Calculate accuracy for memory recall"""
        if not target_words:
            return 0.0
        
        user_words = user_response.lower().split()
        target_words_lower = [word.lower() for word in target_words]
        
        matches = 0
        for target_word in target_words_lower:
            # Check for exact matches or partial matches
            for user_word in user_words:
                if target_word in user_word or user_word in target_word:
                    matches += 1
                    break
        
        return matches / len(target_words)

    def _calculate_reasoning_accuracy(self, expected_answer: str, user_response: str) -> float:
        """Calculate accuracy for reasoning questions"""
        user_lower = user_response.lower().strip()
        expected_lower = expected_answer.lower().strip()
        
        # Exact match
        if expected_lower == user_lower:
            return 1.0
        
        # Partial match
        if expected_lower in user_lower or user_lower in expected_lower:
            return 0.7
        
        # Semantic similarity (basic)
        if len(expected_lower) > 2 and len(user_lower) > 2:
            if expected_lower[:3] == user_lower[:3]:
                return 0.5
        
        return 0.0

    def _calculate_time_score(self, response_time: float, optimal_time: float) -> float:
        """Calculate score based on response time"""
        if response_time <= optimal_time:
            return 1.0
        elif response_time <= optimal_time * 2:
            return 0.8
        elif response_time <= optimal_time * 3:
            return 0.6
        else:
            return 0.4

    def _calculate_completeness(self, expected_count: int, user_response: str) -> float:
        """Calculate completeness of response"""
        word_count = len(user_response.split())
        
        if word_count >= expected_count:
            return 1.0
        else:
            return word_count / expected_count

    def _calculate_fluency(self, user_response: str) -> float:
        """Calculate verbal fluency score"""
        word_count = len(user_response.split())
        
        if word_count >= 10:
            return 1.0
        elif word_count >= 5:
            return 0.8
        elif word_count >= 3:
            return 0.6
        else:
            return 0.4

    def _calculate_category_fluency(self, items: List[str], response_time: float) -> float:
        """Calculate fluency for category naming"""
        if response_time <= 0:
            return 0.0
        
        items_per_minute = (len(items) / response_time) * 60
        
        if items_per_minute >= 30:  # 30+ items per minute
            return 1.0
        elif items_per_minute >= 20:
            return 0.8
        elif items_per_minute >= 10:
            return 0.6
        else:
            return 0.4

    def _calculate_engagement(self, user_response: str) -> float:
        """Calculate engagement level from response"""
        if not user_response.strip():
            return 0.0
        
        word_count = len(user_response.split())
        
        # Check for engagement indicators
        engagement_words = ["yes", "okay", "sure", "good", "nice", "fun", "like"]
        disengagement_words = ["no", "don't", "can't", "won't", "tired", "stop"]
        
        user_lower = user_response.lower()
        
        engagement_score = 0.5  # Base score
        
        if any(word in user_lower for word in engagement_words):
            engagement_score += 0.3
        
        if any(word in user_lower for word in disengagement_words):
            engagement_score -= 0.3
        
        if word_count >= 5:  # Longer responses indicate engagement
            engagement_score += 0.2
        
        return max(0.0, min(1.0, engagement_score))

    def _extract_items_from_response(self, user_response: str) -> List[str]:
        """Extract individual items from category naming response"""
        # Simple extraction - split by common separators
        separators = [',', 'and', '&', ';', '\n']
        
        items = [user_response]
        for sep in separators:
            new_items = []
            for item in items:
                new_items.extend(item.split(sep))
            items = new_items
        
        # Clean and filter items
        cleaned_items = []
        for item in items:
            cleaned = item.strip().lower()
            if cleaned and len(cleaned) > 1:
                cleaned_items.append(cleaned)
        
        return cleaned_items

    def get_session_category(self, session_score: float) -> str:
        """Categorize session performance"""
        if session_score >= 80:
            return "Excellent"
        elif session_score >= 60:
            return "Good"
        elif session_score >= 40:
            return "Needs Practice"
        else:
            return "Needs Attention"

    def get_trend_analysis(self, session: CognitiveSession, historical_scores: List[float]) -> Dict[str, Any]:
        """Analyze performance trends (non-diagnostic)"""
        if len(historical_scores) < 2:
            return {"trend": "insufficient_data"}
        
        current_score = session.get_current_session_score()
        recent_avg = sum(historical_scores[-3:]) / min(3, len(historical_scores))
        overall_avg = sum(historical_scores) / len(historical_scores)
        
        # Calculate trend
        if current_score > recent_avg + 10:
            trend = "improving"
        elif current_score < recent_avg - 10:
            trend = "declining"
        else:
            trend = "stable"
        
        return {
            "trend": trend,
            "current_score": current_score,
            "recent_average": recent_avg,
            "overall_average": overall_avg,
            "session_count": len(historical_scores),
            "category": self.get_session_category(current_score)
        }

    def generate_encouragement(self, result: ExerciseResult) -> str:
        """Generate encouraging feedback based on performance"""
        score_percentage = (result.score / result.max_score) * 100
        
        if score_percentage >= 90:
            messages = [
                "Excellent work! You're doing wonderfully!",
                "Outstanding! That was really well done!",
                "Perfect! You're really sharp today!"
            ]
        elif score_percentage >= 70:
            messages = [
                "Great job! You're doing really well!",
                "Very good! Keep up the excellent work!",
                "Well done! That was a solid effort!"
            ]
        elif score_percentage >= 50:
            messages = [
                "Good effort! You're making progress!",
                "Nice try! You're getting the hang of this!",
                "Good work! Let's keep practicing together!"
            ]
        else:
            messages = [
                "That's okay! Let's try something a bit easier.",
                "No worries! We'll work on this together.",
                "It's alright! Every attempt helps you improve."
            ]
        
        import random
        return random.choice(messages)

    def should_adjust_difficulty(self, session: CognitiveSession) -> str:
        """Determine if difficulty should be adjusted"""
        if len(session.session_scores) < 2:
            return session.current_difficulty
        
        recent_scores = session.session_scores[-3:]
        avg_score = sum(recent_scores) / len(recent_scores)
        
        current_difficulty = session.current_difficulty
        
        if avg_score >= 0.8 and current_difficulty == "easy":
            return "medium"
        elif avg_score >= 0.8 and current_difficulty == "medium":
            return "hard"
        elif avg_score <= 0.4 and current_difficulty == "hard":
            return "medium"
        elif avg_score <= 0.4 and current_difficulty == "medium":
            return "easy"
        
        return current_difficulty