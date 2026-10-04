"""
Mode Controller - Enforces structured conversation flows
Controls conversation progression and prevents mode mixing
"""
import logging
import sys
import os
from typing import Dict, Any, Tuple, Optional

# Add the src directory to Python path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from cognitive_session import CognitiveSession, CognitiveMode, ModeStep
from multilingual_exercises import MultilingualExerciseManager, IndianLanguage

logger = logging.getLogger("mode_controller")


class ModeController:
    """Controls conversation flow and mode transitions"""
    
    def __init__(self):
        self.multilingual_manager = MultilingualExerciseManager()
        
        # Language mapping
        self.language_map = {
            "hindi": "hi-IN",
            "tamil": "ta-IN", 
            "telugu": "te-IN",
            "bengali": "bn-IN",
            "marathi": "mr-IN",
            "gujarati": "gu-IN",
            "kannada": "kn-IN",
            "malayalam": "ml-IN",
            "punjabi": "pa-IN",
            "english": "en-US"
        }

    def get_next_prompt(self, session: CognitiveSession, user_input: str = "") -> Tuple[str, bool]:
        """
        Generate next prompt based on current session state
        Returns: (prompt_text, should_wait_for_response)
        """
        logger.info(f"Getting next prompt for mode: {session.current_mode}, step: {session.current_step}")
        
        if session.current_mode == CognitiveMode.LANGUAGE_SELECTION:
            return self._handle_language_selection(session, user_input)
        elif session.current_mode == CognitiveMode.MEMORY_CHECK_IN:
            return self._handle_memory_check(session, user_input)
        elif session.current_mode == CognitiveMode.COGNITIVE_EXERCISE:
            return self._handle_cognitive_exercise(session, user_input)
        elif session.current_mode == CognitiveMode.EMOTIONAL_SUPPORT:
            return self._handle_emotional_support(session, user_input)
        elif session.current_mode == CognitiveMode.DAILY_SUMMARY:
            return self._handle_daily_summary(session, user_input)
        else:
            return self._handle_mode_selection(session, user_input)

    def _handle_language_selection(self, session: CognitiveSession, user_input: str) -> Tuple[str, bool]:
        """Handle language selection flow"""
        if session.current_step == ModeStep.GREETING:
            session.current_step = ModeStep.LANGUAGE_CONFIRM
            return ("Hello! I am your Cognitive Companion. I'm here to help you with gentle brain exercises. I can speak with you in English, or if you prefer, I also speak Hindi, Tamil, Telugu, Bengali, Marathi, Gujarati, Kannada, Malayalam, and Punjabi. Which language would you like to use?", True)
        
        elif session.current_step == ModeStep.LANGUAGE_PROMPT:
            session.current_step = ModeStep.LANGUAGE_CONFIRM
            return ("I can speak with you in English, or if you prefer, I also speak Hindi, Tamil, Telugu, Bengali, Marathi, Gujarati, Kannada, Malayalam, and Punjabi. Which language would you like to use?", True)
        
        elif session.current_step == ModeStep.LANGUAGE_CONFIRM:
            # Parse language choice
            detected_language = self._parse_language_choice(user_input)
            session.language = detected_language
            session.language_confirmed = True
            
            # Transition to mode selection - ask what they want to do
            session.current_mode = CognitiveMode.COGNITIVE_EXERCISE  # Start with exercises
            session.current_step = ModeStep.EXERCISE_INTRO
            
            lang_name = self._get_language_name(detected_language)
            return (f"{lang_name} selected. I will speak with you in this language. Would you like to start with a memory exercise, thinking exercise, or mood check?", True)
        
        return ("Let me help you choose a language.", True)

    def _handle_memory_check(self, session: CognitiveSession, user_input: str) -> Tuple[str, bool]:
        """Handle memory check exercise flow"""
        if session.current_step == ModeStep.MEMORY_INTRO:
            session.current_step = ModeStep.MEMORY_WORDS
            return ("Let's do a memory exercise. I will say three words. Please try to remember them.", False)
        
        elif session.current_step == ModeStep.MEMORY_WORDS:
            # Get memory words based on language and difficulty
            language_enum = self._get_language_enum(session.language)
            words = self.multilingual_manager.get_memory_words(language_enum)
            
            # Store words in session for later evaluation
            session.current_exercise_data = {
                "type": "memory_recall",
                "target_words": words,
                "difficulty": session.current_difficulty
            }
            
            session.current_step = ModeStep.MEMORY_DISTRACTION
            words_str = ", ".join(words)
            return (f"The three words are: {words_str}. Please remember them.", False)
        
        elif session.current_step == ModeStep.MEMORY_DISTRACTION:
            session.current_step = ModeStep.MEMORY_RECALL
            return ("How are you feeling today?", True)
        
        elif session.current_step == ModeStep.MEMORY_RECALL:
            session.current_step = ModeStep.MEMORY_FEEDBACK
            return ("Now, can you tell me the three words I said earlier?", True)
        
        elif session.current_step == ModeStep.MEMORY_FEEDBACK:
            # This will be handled by the cognitive engine for evaluation
            return self._transition_to_next_mode(session)
        
        return ("Let's continue with the memory exercise.", True)

    def _handle_cognitive_exercise(self, session: CognitiveSession, user_input: str) -> Tuple[str, bool]:
        """Handle cognitive exercise flow"""
        if session.current_step == ModeStep.EXERCISE_INTRO:
            session.current_step = ModeStep.EXERCISE_INSTRUCTION
            return ("Let's do some thinking exercises to keep your mind active.", False)
        
        elif session.current_step == ModeStep.EXERCISE_INSTRUCTION:
            # Choose exercise type based on session progress
            exercise_type = self._choose_exercise_type(session)
            session.current_exercise_data = {"type": exercise_type}
            
            if exercise_type == "category_naming":
                session.current_step = ModeStep.EXERCISE_EXECUTION
                return ("Please name 5 animals.", True)
            elif exercise_type == "reasoning":
                language_enum = self._get_language_enum(session.language)
                question, answer = self.multilingual_manager.get_reasoning_question(language_enum)
                session.current_exercise_data.update({"question": question, "expected_answer": answer})
                session.current_step = ModeStep.EXERCISE_EXECUTION
                return (question, True)
            else:
                session.current_step = ModeStep.EXERCISE_EXECUTION
                return ("Let's count from 1 to 10 together.", True)
        
        elif session.current_step == ModeStep.EXERCISE_EXECUTION:
            session.current_step = ModeStep.EXERCISE_EVALUATION
            return ("Good effort! Let me think about that.", False)
        
        elif session.current_step == ModeStep.EXERCISE_EVALUATION:
            # This will be handled by the cognitive engine for evaluation
            return self._transition_to_next_mode(session)
        
        return ("Let's continue with the exercise.", True)

    def _handle_emotional_support(self, session: CognitiveSession, user_input: str) -> Tuple[str, bool]:
        """Handle emotional support flow"""
        if session.current_step == ModeStep.MOOD_CHECK:
            session.current_step = ModeStep.MOOD_RESPONSE
            return ("How are you feeling today? Tell me about your mood.", True)
        
        elif session.current_step == ModeStep.MOOD_RESPONSE:
            session.current_step = ModeStep.MOOD_SUPPORT
            # Analyze mood from user input (simple keyword detection)
            mood_level = self._analyze_mood(user_input)
            session.add_mood_entry(mood_level, user_input, user_input)
            
            if mood_level <= 2:
                return ("I'm sorry you're feeling this way. Remember, it's okay to have difficult days. Would you like to try a breathing exercise?", True)
            else:
                return ("I'm glad to hear you're feeling well! That's wonderful. Let's keep that positive energy going.", False)
        
        elif session.current_step == ModeStep.MOOD_SUPPORT:
            return self._transition_to_next_mode(session)
        
        return ("Let's talk about how you're feeling.", True)

    def _handle_daily_summary(self, session: CognitiveSession, user_input: str) -> Tuple[str, bool]:
        """Handle daily summary generation"""
        if session.current_step == ModeStep.SUMMARY_GENERATION:
            session.current_step = ModeStep.SUMMARY_DELIVERY
            
            # Generate summary based on session data
            summary = self._generate_session_summary(session)
            return (summary, False)
        
        elif session.current_step == ModeStep.SUMMARY_DELIVERY:
            session.current_step = ModeStep.SESSION_END
            return ("Great job today! I enjoyed our time together. See you next time!", False)
        
        elif session.current_step == ModeStep.SESSION_END:
            return ("Thank you for the session. Take care!", False)
        
        return ("Let me summarize our session.", False)

    def _handle_mode_selection(self, session: CognitiveSession, user_input: str) -> Tuple[str, bool]:
        """Handle mode selection when user chooses what to do"""
        user_lower = user_input.lower()
        
        if "memory" in user_lower:
            session.current_mode = CognitiveMode.MEMORY_CHECK_IN
            session.current_step = ModeStep.MEMORY_INTRO
            return self._handle_memory_check(session, "")
        elif "thinking" in user_lower or "exercise" in user_lower:
            session.current_mode = CognitiveMode.COGNITIVE_EXERCISE
            session.current_step = ModeStep.EXERCISE_INTRO
            return self._handle_cognitive_exercise(session, "")
        elif "mood" in user_lower or "feeling" in user_lower:
            session.current_mode = CognitiveMode.EMOTIONAL_SUPPORT
            session.current_step = ModeStep.MOOD_CHECK
            return self._handle_emotional_support(session, "")
        else:
            return ("Would you like to do a memory exercise, thinking exercise, or mood check?", True)

    def _transition_to_next_mode(self, session: CognitiveSession) -> Tuple[str, bool]:
        """Decide what to do next based on session state"""
        # Check if session should end
        if session.should_end_session():
            session.current_mode = CognitiveMode.DAILY_SUMMARY
            session.current_step = ModeStep.SUMMARY_GENERATION
            return self._handle_daily_summary(session, "")
        
        # Continue with another exercise or check mood
        if session.exercise_count < 3:
            return ("Would you like to try another exercise, or shall we check how you're feeling?", True)
        else:
            session.current_mode = CognitiveMode.DAILY_SUMMARY
            session.current_step = ModeStep.SUMMARY_GENERATION
            return self._handle_daily_summary(session, "")

    def _parse_language_choice(self, user_input: str) -> str:
        """Parse user's language choice"""
        user_lower = user_input.lower()
        
        # Check for explicit English responses first
        english_indicators = ["english", "continue", "yes", "ok", "okay", "sure", "fine", "good"]
        if any(indicator in user_lower for indicator in english_indicators):
            return "en-US"
        
        # Check for other languages
        for lang_name, lang_code in self.language_map.items():
            if lang_name in user_lower:
                return lang_code
        
        # Default to English if no match
        return "en-US"

    def _get_language_name(self, language_code: str) -> str:
        """Get language name from code"""
        name_map = {
            "hi-IN": "Hindi",
            "ta-IN": "Tamil",
            "te-IN": "Telugu", 
            "bn-IN": "Bengali",
            "mr-IN": "Marathi",
            "gu-IN": "Gujarati",
            "kn-IN": "Kannada",
            "ml-IN": "Malayalam",
            "pa-IN": "Punjabi",
            "en-US": "English"
        }
        return name_map.get(language_code, "English")

    def _get_language_enum(self, language_code: str) -> IndianLanguage:
        """Convert language code to enum"""
        enum_map = {
            "hi-IN": IndianLanguage.HINDI,
            "ta-IN": IndianLanguage.TAMIL,
            "te-IN": IndianLanguage.TELUGU,
            "bn-IN": IndianLanguage.BENGALI,
            "mr-IN": IndianLanguage.MARATHI,
            "gu-IN": IndianLanguage.GUJARATI,
            "kn-IN": IndianLanguage.KANNADA,
            "ml-IN": IndianLanguage.MALAYALAM,
            "pa-IN": IndianLanguage.PUNJABI
        }
        return enum_map.get(language_code, IndianLanguage.HINDI)

    def _choose_exercise_type(self, session: CognitiveSession) -> str:
        """Choose appropriate exercise type based on session progress"""
        exercise_types = ["category_naming", "reasoning", "counting"]
        
        # Simple rotation based on exercise count
        return exercise_types[session.exercise_count % len(exercise_types)]

    def _analyze_mood(self, user_input: str) -> int:
        """Simple mood analysis (1-5 scale)"""
        user_lower = user_input.lower()
        
        positive_words = ["good", "great", "happy", "fine", "wonderful", "excellent", "okay"]
        negative_words = ["sad", "tired", "bad", "awful", "terrible", "depressed", "worried"]
        
        if any(word in user_lower for word in positive_words):
            return 4
        elif any(word in user_lower for word in negative_words):
            return 2
        else:
            return 3  # Neutral

    def _generate_session_summary(self, session: CognitiveSession) -> str:
        """Generate session summary"""
        score = session.get_current_session_score()
        exercise_count = session.exercise_count
        
        if score >= 80:
            performance = "excellent"
        elif score >= 60:
            performance = "good"
        else:
            performance = "you tried your best"
        
        return f"Today we completed {exercise_count} exercises together. Your performance was {performance}. You scored {score:.0f} points. Keep up the great work!"

    def should_escalate(self, session: CognitiveSession, user_input: str) -> bool:
        """Check if conversation should be escalated to human support"""
        distress_indicators = [
            "help me", "scared", "confused", "lost", "don't know where",
            "can't remember", "emergency", "hurt", "pain", "sick"
        ]
        
        user_lower = user_input.lower()
        return any(indicator in user_lower for indicator in distress_indicators)

    def enforce_safety(self, session: CognitiveSession, user_input: str) -> Optional[str]:
        """Enforce safety rules and return safety response if needed"""
        user_lower = user_input.lower()
        
        # Check for medical questions
        medical_keywords = ["diagnose", "medicine", "treatment", "doctor", "symptoms", "disease"]
        if any(keyword in user_lower for keyword in medical_keywords):
            return "I'm not a doctor and cannot provide medical advice. Please speak with a healthcare professional for medical concerns."
        
        # Check for distress
        if self.should_escalate(session, user_input):
            session.distress_detected = True
            return "I'm concerned about you. Please reach out to a family member, friend, or healthcare professional for support."
        
        return None