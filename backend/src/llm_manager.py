"""
LLM Manager with fallback support for multilingual agent
"""
import logging
import os
from typing import Optional
from livekit.plugins import google, openai
from livekit.agents import llm

logger = logging.getLogger("llm_manager")


class LLMManager:
    """Manages LLM selection with fallback support"""
    
    def __init__(self):
        self.google_api_key = os.getenv("GOOGLE_API_KEY")
        self.openai_api_key = os.getenv("OPENAI_API_KEY")
        self.current_llm = None
        self.llm_type = None

    def get_available_llm(self) -> Optional[llm.LLM]:
        """Get the best available LLM with fallback support"""
        
        # Try OpenAI first (more reliable for multilingual)
        if self.openai_api_key and self.openai_api_key != "your_openai_api_key_here":
            try:
                logger.info("Using OpenAI GPT-4 for multilingual support")
                self.current_llm = openai.LLM(model="gpt-4o-mini")
                self.llm_type = "openai"
                return self.current_llm
            except Exception as e:
                logger.warning(f"OpenAI LLM failed to initialize: {e}")
        
        # Fallback to Google Gemini
        if self.google_api_key:
            try:
                logger.info("Using Google Gemini 2.5 Flash")
                self.current_llm = google.LLM(model="gemini-2.5-flash")
                self.llm_type = "google"
                return self.current_llm
            except Exception as e:
                logger.warning(f"Google LLM failed to initialize: {e}")
        
        # If both fail, try Gemini 1.5 Flash (lower quota usage)
        if self.google_api_key:
            try:
                logger.info("Falling back to Google Gemini 1.5 Flash")
                self.current_llm = google.LLM(model="gemini-1.5-flash")
                self.llm_type = "google"
                return self.current_llm
            except Exception as e:
                logger.error(f"All LLM options failed: {e}")
        
        logger.error("No working LLM available. Please check your API keys.")
        return None

    def get_llm_with_language_hint(self, language_hint: str) -> Optional[llm.LLM]:
        """Get LLM with language-specific configuration"""
        base_llm = self.get_available_llm()
        
        if not base_llm:
            return None
        
        # For OpenAI, we can set system messages more effectively
        if self.llm_type == "openai":
            # OpenAI handles multilingual better with system messages
            return base_llm
        
        # For Google, return the base LLM (language hint handled in agent instructions)
        return base_llm

    def is_quota_exceeded_error(self, error: Exception) -> bool:
        """Check if error is due to quota exceeded"""
        error_str = str(error).lower()
        return any(phrase in error_str for phrase in [
            "quota exceeded", "too many requests", "429", 
            "resource_exhausted", "rate limit"
        ])

    def get_fallback_llm(self) -> Optional[llm.LLM]:
        """Get fallback LLM when primary fails"""
        if self.llm_type == "google" and self.openai_api_key:
            logger.info("Switching to OpenAI due to Google quota issues")
            try:
                self.current_llm = openai.LLM(model="gpt-4o-mini")
                self.llm_type = "openai"
                return self.current_llm
            except Exception as e:
                logger.error(f"Fallback to OpenAI failed: {e}")
        
        return None