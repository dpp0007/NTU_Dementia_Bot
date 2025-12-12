"""
Cognitive Exercise Implementations for Dementia Companion Agent
"""
import random
from typing import List, Dict, Any, Tuple
from dataclasses import dataclass
from enum import Enum


class ExerciseType(Enum):
    MEMORY_RECALL = "memory_recall"
    VERBAL_FLUENCY = "verbal_fluency"
    CATEGORY_NAMING = "category_naming"
    SIMPLE_REASONING = "simple_reasoning"
    NUMBER_SEQUENCE = "number_sequence"
    CLOCK_READING = "clock_reading"


class DifficultyLevel(Enum):
    EASY = 1
    MEDIUM = 2
    HARD = 3


@dataclass
class ExerciseResult:
    exercise_type: ExerciseType
    difficulty: DifficultyLevel
    score: float
    max_score: float
    response_time_seconds: float
    user_response: str
    correct_answer: str
    hints_used: int
    completed: bool


class CognitiveExerciseManager:
    """Manages cognitive exercises and difficulty adaptation"""
    
    def __init__(self):
        self.current_difficulty = DifficultyLevel.EASY
        self.exercise_history: List[ExerciseResult] = []
        
        # Word lists for memory exercises
        self.easy_words = [
            ["cat", "book", "tree"],
            ["sun", "car", "dog"],
            ["red", "big", "run"],
            ["home", "food", "love"],
            ["bird", "fish", "moon"]
        ]
        
        self.medium_words = [
            ["elephant", "bicycle", "garden"],
            ["mountain", "kitchen", "purple"],
            ["telephone", "butterfly", "ocean"],
            ["hospital", "rainbow", "guitar"],
            ["computer", "sandwich", "flower"]
        ]
        
        self.hard_words = [
            ["democracy", "architecture", "philosophy"],
            ["refrigerator", "constellation", "encyclopedia"],
            ["transportation", "communication", "investigation"],
            ["responsibility", "extraordinary", "understanding"],
            ["organization", "appreciation", "determination"]
        ]
        
        # Categories for fluency exercises
        self.fluency_categories = {
            DifficultyLevel.EASY: [
                ("animals", ["dog", "cat", "bird", "fish", "cow"]),
                ("colors", ["red", "blue", "green", "yellow", "black"]),
                ("foods", ["apple", "bread", "milk", "egg", "rice"])
            ],
            DifficultyLevel.MEDIUM: [
                ("fruits", ["apple", "banana", "orange", "grape", "strawberry"]),
                ("vehicles", ["car", "bus", "train", "plane", "bike"]),
                ("clothes", ["shirt", "pants", "dress", "shoes", "hat"])
            ],
            DifficultyLevel.HARD: [
                ("professions", ["doctor", "teacher", "engineer", "lawyer", "chef"]),
                ("countries", ["USA", "Canada", "France", "Japan", "Brazil"]),
                ("musical instruments", ["piano", "guitar", "violin", "drums", "flute"])
            ]
        }
        
        # Reasoning questions
        self.reasoning_questions = {
            DifficultyLevel.EASY: [
                ("Which is bigger, a car or a bicycle?", "car"),
                ("What do you use to eat soup?", "spoon"),
                ("Where do you sleep?", "bed"),
                ("What color is grass?", "green"),
                ("How many legs does a dog have?", "four")
            ],
            DifficultyLevel.MEDIUM: [
                ("If it's raining, what should you take outside?", "umbrella"),
                ("What season comes after winter?", "spring"),
                ("Where would you go to buy medicine?", "pharmacy"),
                ("What do you call a baby cat?", "kitten"),
                ("Which meal do you eat in the morning?", "breakfast")
            ],
            DifficultyLevel.HARD: [
                ("If today is Tuesday, what day was it yesterday?", "monday"),
                ("What do you call the person who cuts your hair?", "barber"),
                ("Which is heavier, a pound of feathers or a pound of rocks?", "same"),
                ("What comes next: January, February, March, ...?", "april"),
                ("If you have 5 apples and eat 2, how many are left?", "three")
            ]
        }
        
        # Number sequences
        self.number_sequences = {
            DifficultyLevel.EASY: [
                ([1, 2, 3], "simple counting"),
                ([2, 4, 6], "even numbers"),
                ([5, 10, 15], "counting by fives")
            ],
            DifficultyLevel.MEDIUM: [
                ([1, 3, 5, 7], "odd numbers"),
                ([10, 20, 30, 40], "counting by tens"),
                ([2, 4, 8, 16], "doubling")
            ],
            DifficultyLevel.HARD: [
                ([1, 1, 2, 3, 5], "fibonacci sequence"),
                ([100, 90, 80, 70], "counting down by tens"),
                ([3, 6, 12, 24], "doubling from 3")
            ]
        }

    def get_memory_words(self, difficulty: DifficultyLevel = None) -> List[str]:
        """Get 3 words for memory exercise based on difficulty"""
        if difficulty is None:
            difficulty = self.current_difficulty
            
        if difficulty == DifficultyLevel.EASY:
            return random.choice(self.easy_words)
        elif difficulty == DifficultyLevel.MEDIUM:
            return random.choice(self.medium_words)
        else:
            return random.choice(self.hard_words)

    def get_fluency_category(self, difficulty: DifficultyLevel = None) -> Tuple[str, List[str]]:
        """Get category and expected answers for fluency exercise"""
        if difficulty is None:
            difficulty = self.current_difficulty
            
        return random.choice(self.fluency_categories[difficulty])

    def get_reasoning_question(self, difficulty: DifficultyLevel = None) -> Tuple[str, str]:
        """Get reasoning question and expected answer"""
        if difficulty is None:
            difficulty = self.current_difficulty
            
        return random.choice(self.reasoning_questions[difficulty])

    def get_number_sequence(self, difficulty: DifficultyLevel = None) -> Tuple[List[int], str]:
        """Get number sequence and description"""
        if difficulty is None:
            difficulty = self.current_difficulty
            
        return random.choice(self.number_sequences[difficulty])

    def evaluate_memory_recall(self, target_words: List[str], user_words: List[str]) -> float:
        """Evaluate memory recall performance (0.0 to 1.0)"""
        if not user_words:
            return 0.0
            
        # Normalize words for comparison
        target_normalized = [word.lower().strip() for word in target_words]
        user_normalized = [word.lower().strip() for word in user_words]
        
        # Count matches (allow partial matches)
        matches = 0
        for user_word in user_normalized:
            for target_word in target_normalized:
                if user_word in target_word or target_word in user_word:
                    matches += 1
                    break
        
        return min(1.0, matches / len(target_words))

    def evaluate_fluency_response(self, category: str, expected_answers: List[str], 
                                user_answers: List[str], target_count: int = 5) -> float:
        """Evaluate verbal fluency performance"""
        if not user_answers:
            return 0.0
            
        # Count valid answers (can be more flexible than exact matches)
        valid_count = min(len(user_answers), target_count)
        return valid_count / target_count

    def evaluate_reasoning_response(self, expected_answer: str, user_answer: str) -> float:
        """Evaluate reasoning question response"""
        if not user_answer:
            return 0.0
            
        expected_normalized = expected_answer.lower().strip()
        user_normalized = user_answer.lower().strip()
        
        # Exact match
        if expected_normalized == user_normalized:
            return 1.0
            
        # Partial match
        if expected_normalized in user_normalized or user_normalized in expected_normalized:
            return 0.7
            
        # Semantic similarity (basic)
        if len(expected_normalized) > 3 and len(user_normalized) > 3:
            if expected_normalized[:3] == user_normalized[:3]:
                return 0.5
                
        return 0.0

    def adjust_difficulty(self, recent_scores: List[float]):
        """Adjust difficulty based on recent performance"""
        if len(recent_scores) < 3:
            return
            
        avg_score = sum(recent_scores) / len(recent_scores)
        
        if avg_score >= 0.8 and self.current_difficulty != DifficultyLevel.HARD:
            # Increase difficulty
            if self.current_difficulty == DifficultyLevel.EASY:
                self.current_difficulty = DifficultyLevel.MEDIUM
            else:
                self.current_difficulty = DifficultyLevel.HARD
                
        elif avg_score <= 0.4 and self.current_difficulty != DifficultyLevel.EASY:
            # Decrease difficulty
            if self.current_difficulty == DifficultyLevel.HARD:
                self.current_difficulty = DifficultyLevel.MEDIUM
            else:
                self.current_difficulty = DifficultyLevel.EASY

    def record_exercise_result(self, result: ExerciseResult):
        """Record exercise result and adjust difficulty"""
        self.exercise_history.append(result)
        
        # Get recent scores for difficulty adjustment
        recent_results = self.exercise_history[-5:]  # Last 5 exercises
        recent_scores = [r.score / r.max_score for r in recent_results if r.completed]
        
        if len(recent_scores) >= 3:
            self.adjust_difficulty(recent_scores)

    def get_performance_summary(self, days: int = 7) -> Dict[str, Any]:
        """Get performance summary for recent exercises"""
        if not self.exercise_history:
            return {"message": "No exercises completed yet"}
            
        recent_exercises = self.exercise_history[-20:]  # Last 20 exercises
        
        total_exercises = len(recent_exercises)
        completed_exercises = len([r for r in recent_exercises if r.completed])
        
        if completed_exercises == 0:
            return {"message": "No completed exercises to analyze"}
            
        avg_score = sum(r.score / r.max_score for r in recent_exercises if r.completed) / completed_exercises
        
        # Exercise type breakdown
        type_counts = {}
        for result in recent_exercises:
            exercise_type = result.exercise_type.value
            if exercise_type not in type_counts:
                type_counts[exercise_type] = {"count": 0, "avg_score": 0}
            type_counts[exercise_type]["count"] += 1
            type_counts[exercise_type]["avg_score"] += result.score / result.max_score
            
        # Calculate averages
        for exercise_type in type_counts:
            count = type_counts[exercise_type]["count"]
            type_counts[exercise_type]["avg_score"] /= count
            
        return {
            "total_exercises": total_exercises,
            "completed_exercises": completed_exercises,
            "completion_rate": completed_exercises / total_exercises,
            "average_score": avg_score,
            "current_difficulty": self.current_difficulty.name,
            "exercise_breakdown": type_counts
        }

    def get_encouragement_message(self, score: float, max_score: float) -> str:
        """Generate encouraging feedback based on performance"""
        percentage = (score / max_score) * 100 if max_score > 0 else 0
        
        if percentage >= 90:
            return random.choice([
                "Excellent work! You're doing wonderfully!",
                "Outstanding! That was really well done!",
                "Perfect! You're really sharp today!"
            ])
        elif percentage >= 70:
            return random.choice([
                "Great job! You're doing really well!",
                "Very good! Keep up the excellent work!",
                "Well done! That was a solid effort!"
            ])
        elif percentage >= 50:
            return random.choice([
                "Good effort! You're making progress!",
                "Nice try! You're getting the hang of this!",
                "Good work! Let's keep practicing together!"
            ])
        else:
            return random.choice([
                "That's okay! Let's try something a bit easier.",
                "No worries! We'll work on this together.",
                "It's alright! Every attempt helps you improve."
            ])

    def get_difficulty_adjustment_message(self, old_difficulty: DifficultyLevel, 
                                        new_difficulty: DifficultyLevel) -> str:
        """Generate message for difficulty changes"""
        if new_difficulty.value > old_difficulty.value:
            return "You're doing so well! Let's try something a bit more challenging."
        elif new_difficulty.value < old_difficulty.value:
            return "Let's try something a little easier. We'll build up your confidence!"
        else:
            return "You're doing great at this level! Let's keep practicing."