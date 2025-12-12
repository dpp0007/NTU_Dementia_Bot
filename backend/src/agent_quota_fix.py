import logging
import asyncio
from typing import Optional

from dotenv import load_dotenv
from livekit.agents import (
    Agent,
    AgentSession,
    JobContext,
    JobProcess,
    MetricsCollectedEvent,
    RoomInputOptions,
    WorkerOptions,
    cli,
    metrics,
    tokenize,
    function_tool,
    RunContext
)
from livekit.plugins import murf, silero, google, deepgram, noise_cancellation
from livekit.plugins.turn_detector.multilingual import MultilingualModel

# Import our language manager
from language_manager import LanguageManager, SupportedLanguage

logger = logging.getLogger("agent")

load_dotenv(".env.local")


class MultilingualDementiaCognitiveCompanion(Agent):
    def __init__(self) -> None:
        # Load multilingual system prompt from file
        import os
        prompt_path = os.path.join(os.path.dirname(__file__), "..", "MULTILINGUAL_AGENT_SYSTEM_PROMPT.md")
        with open(prompt_path, "r", encoding="utf-8") as f:
            system_prompt = f.read()
        
        super().__init__(
            instructions=system_prompt,
        )
        
        # Initialize language manager
        self.language_manager = LanguageManager()
        self.session_ref: Optional[AgentSession] = None
        self.language_selected = False

    @function_tool
    async def update_language(self, context: RunContext, language_choice: str):
        """
        Update the agent's language settings based on user selection.
        
        Args:
            language_choice: The language chosen by the user (e.g., "Hindi", "Tamil", etc.)
        """
        logger.info(f"Language update requested: {language_choice}")
        
        # Parse the language selection
        selected_language = self.language_manager.parse_language_selection(language_choice)
        
        if selected_language is None:
            logger.warning(f"Unsupported language requested: {language_choice}")
            return self.language_manager.get_unsupported_language_message()
        
        # Update language settings
        deepgram_config, murf_config, llm_hint = self.language_manager.update_language(selected_language)
        
        # Update session components if available
        if self.session_ref:
            try:
                # Update STT configuration
                await self._update_stt_config(deepgram_config)
                
                # Update TTS configuration  
                await self._update_tts_config(murf_config)
                
                # Update LLM context with language hint
                await self._update_llm_context(llm_hint)
                
                self.language_selected = True
                
                logger.info(f"Successfully updated language to {selected_language.value}")
                
                # Return confirmation message in the selected language
                return self.language_manager.get_language_confirmation(selected_language)
                
            except Exception as e:
                logger.error(f"Failed to update language settings: {e}")
                return "I encountered an issue switching languages. Let me try again."
        
        return "Language settings updated successfully."

    async def _update_stt_config(self, deepgram_config: dict):
        """Update STT configuration with new language settings"""
        if hasattr(self.session_ref, '_stt') and self.session_ref._stt:
            # Create new STT instance with updated config
            new_stt = deepgram.STT(**deepgram_config)
            
            # Replace the STT instance
            old_stt = self.session_ref._stt
            self.session_ref._stt = new_stt
            
            # Clean up old instance if needed
            if hasattr(old_stt, 'close'):
                await old_stt.close()
                
            logger.info(f"STT updated with config: {deepgram_config}")

    async def _update_tts_config(self, murf_config: dict):
        """Update TTS configuration with new language settings"""
        if hasattr(self.session_ref, '_tts') and self.session_ref._tts:
            # Create new TTS instance with updated config
            new_tts = murf.TTS(
                voice=murf_config["voice"],
                style=murf_config["style"],
                tokenizer=tokenize.basic.SentenceTokenizer(min_sentence_len=2),
                text_pacing=True
            )
            
            # Replace the TTS instance
            old_tts = self.session_ref._tts
            self.session_ref._tts = new_tts
            
            # Clean up old instance if needed
            if hasattr(old_tts, 'close'):
                await old_tts.close()
                
            logger.info(f"TTS updated with voice: {murf_config['voice']}")

    async def _update_llm_context(self, llm_hint: str):
        """Update LLM context with language hint"""
        if hasattr(self.session_ref, '_llm') and self.session_ref._llm:
            # Add language hint to the system context
            current_instructions = self.instructions
            updated_instructions = f"{current_instructions}\n\nIMPORTANT: {llm_hint}"
            
            # Update instructions
            self.instructions = updated_instructions
            
            logger.info(f"LLM context updated with language hint: {llm_hint}")

    def set_session_reference(self, session: AgentSession):
        """Set reference to the agent session for dynamic updates"""
        self.session_ref = session


def prewarm(proc: JobProcess):
    proc.userdata["vad"] = silero.VAD.load()
    proc.userdata["language_manager"] = LanguageManager()


async def entrypoint(ctx: JobContext):
    # Logging setup
    ctx.log_context_fields = {
        "room": ctx.room.name,
    }
    
    # Get language manager from process data
    language_manager = ctx.proc.userdata.get("language_manager", LanguageManager())
    
    # Get initial configurations
    initial_deepgram_config = language_manager.get_deepgram_config()
    initial_murf_config = language_manager.get_murf_config()
    
    logger.info(f"Starting with language config - STT: {initial_deepgram_config}, TTS: {initial_murf_config}")

    # Create agent instance
    agent = MultilingualDementiaCognitiveCompanion()
    
    # Try to use Gemini 1.5 Flash (lower quota usage) instead of 2.5 Flash
    try:
        llm_instance = google.LLM(model="gemini-1.5-flash")
        logger.info("Using Gemini 1.5 Flash (lower quota usage)")
    except Exception as e:
        logger.error(f"Failed to initialize Gemini 1.5 Flash: {e}")
        logger.info("Please add OPENAI_API_KEY to your .env.local file or wait for Google quota reset")
        return
    
    # Set up voice AI pipeline with initial language configuration
    session = AgentSession(
        # Speech-to-text with dynamic language support
        stt=deepgram.STT(**initial_deepgram_config),
        
        # Large Language Model with lower quota usage
        llm=llm_instance,
        
        # Text-to-speech with dynamic voice support
        tts=murf.TTS(
            voice=initial_murf_config["voice"],
            style=initial_murf_config["style"],
            tokenizer=tokenize.basic.SentenceTokenizer(min_sentence_len=2),
            text_pacing=True
        ),
        
        # VAD and turn detection
        turn_detection=MultilingualModel(),
        vad=ctx.proc.userdata["vad"],
        preemptive_generation=True,
    )
    
    # Set session reference in agent for dynamic updates
    agent.set_session_reference(session)

    # Language switching event handler
    @session.on("user_speech")
    def handle_language_switching(event):
        """Handle potential language switching requests"""
        user_input = event.alternatives[0].text if event.alternatives else ""
        
        # Check for language switch request
        new_language = language_manager.is_language_switch_request(user_input)
        if new_language:
            logger.info(f"Language switch detected: {new_language.value}")
            
            # Update language settings
            deepgram_config, murf_config, llm_hint = language_manager.update_language(new_language)
            
            # Apply updates asynchronously
            async def apply_updates():
                await agent._update_stt_config(deepgram_config)
                await agent._update_tts_config(murf_config)
                await agent._update_llm_context(llm_hint)
            
            # Create task for async updates
            asyncio.create_task(apply_updates())

    # Metrics collection
    usage_collector = metrics.UsageCollector()

    @session.on("metrics_collected")
    def _on_metrics_collected(ev: MetricsCollectedEvent):
        metrics.log_metrics(ev.metrics)
        usage_collector.collect(ev.metrics)

    async def log_usage():
        summary = usage_collector.get_summary()
        logger.info(f"Usage: {summary}")

    ctx.add_shutdown_callback(log_usage)

    # Start the session
    await session.start(
        agent=agent,
        room=ctx.room,
        room_input_options=RoomInputOptions(
            noise_cancellation=noise_cancellation.BVC(),
        ),
    )

    # Join the room and connect to the user
    await ctx.connect()


if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint, prewarm_fnc=prewarm))