import logging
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
)
from livekit.plugins import murf, silero, google, deepgram, noise_cancellation
from livekit.plugins.turn_detector.multilingual import MultilingualModel
from cognitive_engine import CognitiveEngine

logger = logging.getLogger("agent")
load_dotenv(".env.local")


class DementiaCognitiveCompanion(Agent):
    def __init__(self) -> None:
        # Initialize cognitive engine
        self.cognitive_engine = CognitiveEngine()
        
        super().__init__(
            instructions="""You are a Cognitive Companion Voice Agent. Your responses are controlled by a backend cognitive engine that manages conversation flow, exercises, and scoring.

CRITICAL: You must ONLY respond with the exact text provided by the cognitive engine. Do not add, modify, or interpret the response.

Your role is to:
1. Receive the processed response from the cognitive engine
2. Deliver it naturally through text-to-speech
3. Maintain a warm, supportive tone
4. Keep responses short and clear for elderly users

The cognitive engine handles:
- Session state management
- Mode transitions (language selection, exercises, mood checks)
- Exercise evaluation and scoring
- Safety enforcement
- Multilingual support
- Pattern observation

You are NOT responsible for:
- Deciding conversation flow
- Creating exercises
- Evaluating responses
- Managing session state
- Switching languages

Simply deliver the cognitive engine's response with appropriate pacing for TTS.""",
        )
        
    async def process_user_message(self, user_id: str, room_name: str, user_input: str) -> str:
        """Process user input through cognitive engine"""
        try:
            response_text, metadata = self.cognitive_engine.process_user_input(
                user_id=user_id,
                room_name=room_name,
                user_input=user_input
            )
            
            # Log session metadata for monitoring
            logger.info(f"Session metadata: {metadata}")
            
            return response_text
            
        except Exception as e:
            logger.error(f"Error processing user message: {e}")
            return "I'm having trouble right now. Please try again in a moment."


def prewarm(proc: JobProcess):
    proc.userdata["vad"] = silero.VAD.load()


async def entrypoint(ctx: JobContext):
    ctx.log_context_fields = {"room": ctx.room.name}
    
    # Create Google Gemini LLM instance
    try:
        gemini_llm = google.LLM(model="gemini-2.5-flash")
        logger.info("✅ Google Gemini 2.5 Flash initialized successfully")
    except Exception as e:
        logger.error(f"❌ Failed to initialize Gemini LLM: {e}")
        # Fallback to Gemini 1.5 Flash
        try:
            gemini_llm = google.LLM(model="gemini-1.5-flash")
            logger.info("✅ Google Gemini 1.5 Flash initialized successfully (fallback)")
        except Exception as e2:
            logger.error(f"❌ Failed to initialize any Gemini model: {e2}")
            raise
    
    # Configure session with Google Gemini and multilingual support
    session = AgentSession(
        stt=deepgram.STT(
            model="nova-3",  # Use Nova-3 for better multilingual support
            language="multi"  # Multilingual detection
        ),
        llm=gemini_llm,  # Use Google Gemini
        tts=murf.TTS(
            voice="en-US-matthew",  # Use working English voice for now
            style="Conversation",
            tokenizer=tokenize.basic.SentenceTokenizer(min_sentence_len=2),
            text_pacing=True
        ),
        turn_detection=MultilingualModel(),
        vad=ctx.proc.userdata["vad"],
        preemptive_generation=True,
    )

    usage_collector = metrics.UsageCollector()

    @session.on("metrics_collected")
    def _on_metrics_collected(ev: MetricsCollectedEvent):
        metrics.log_metrics(ev.metrics)
        usage_collector.collect(ev.metrics)
    
    # Create agent instance
    agent_instance = DementiaCognitiveCompanion()
    
    @session.on("user_speech")
    def _on_user_speech(event):
        logger.info(f"User speech detected: {event}")
    
    @session.on("agent_speech")
    def _on_agent_speech(event):
        logger.info(f"Agent speech: {event}")
    
    # For now, use the standard LLM without cognitive engine override
    # The cognitive engine integration will be handled separately
    logger.info("Using standard Gemini LLM (cognitive engine integration disabled for stability)")


    async def log_usage():
        summary = usage_collector.get_summary()
        logger.info(f"Usage: {summary}")

    ctx.add_shutdown_callback(log_usage)

    await session.start(
        agent=agent_instance,
        room=ctx.room,
        room_input_options=RoomInputOptions(
            noise_cancellation=noise_cancellation.BVC(),
            close_on_disconnect=False,  # Don't close session when client disconnects briefly
        ),
    )

    await ctx.connect()


if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint, prewarm_fnc=prewarm))