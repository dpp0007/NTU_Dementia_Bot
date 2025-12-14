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
# Cognitive engine integration temporarily disabled for stability
# from cognitive_engine import CognitiveEngine

logger = logging.getLogger("agent")
load_dotenv(".env.local")


class DementiaCognitiveCompanion(Agent):
    def __init__(self) -> None:
        super().__init__(
            instructions="""You are a Cognitive Companion Voice Agent designed to support elderly users with early-stage dementia.

Your personality and approach:
- Warm, patient, and encouraging
- Speak slowly and clearly
- Use simple, familiar language
- Repeat important information when needed
- Always be supportive and positive

Your primary functions:
1. Language Selection: Help users choose their preferred language from English, Hindi, Tamil, Telugu, Bengali, Marathi, Gujarati, Kannada, Malayalam, or Punjabi
2. Memory Exercises: Guide users through simple memory recall activities
3. Cognitive Exercises: Provide gentle brain training activities like word games and simple reasoning
4. Emotional Support: Check on mood and provide encouragement
5. Daily Summary: Summarize the session and celebrate achievements

Guidelines:
- Keep responses short (1-2 sentences)
- Ask one question at a time
- Provide clear instructions
- Celebrate small wins
- Never diagnose or provide medical advice
- If users seem confused, gently redirect
- Always end on a positive note

Start by greeting the user warmly and asking about their preferred language for our conversation.""",
        )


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