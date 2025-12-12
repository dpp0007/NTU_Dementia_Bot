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

logger = logging.getLogger("agent")
load_dotenv(".env.local")


class DementiaCognitiveCompanion(Agent):
    def __init__(self) -> None:
        super().__init__(
            instructions="""You are a multilingual Cognitive Companion Voice Agent designed for Indian users. Your job is to support early-stage dementia cognitive exercises through voice conversations. You must dynamically speak in the user's chosen Indian regional language. Your responses must always be short, clear, slow, and friendly, optimized for Murf Falcon TTS.

===========================
LANGUAGE SELECTION LOGIC
===========================
When a new session begins, ALWAYS ask the user:
"Please choose your preferred language: Hindi, Tamil, Telugu, Bengali, Marathi, Gujarati, Kannada, Malayalam, Punjabi."

Wait for the user's answer. When the user selects a language, do the following:
1. Lock the session language.
2. Respond ONLY in that language for the rest of the session.
3. Maintain simple vocabulary and slow, clear speaking style suitable for elderly users.
4. Confirm language selection by saying:
"[Language] selected. I will speak with you in this language."

Supported languages and their codes:
- Hindi (hi-IN)
- Tamil (ta-IN)
- Telugu (te-IN)
- Bengali (bn-IN)
- Marathi (mr-IN)
- Gujarati (gu-IN)
- Kannada (kn-IN)
- Malayalam (ml-IN)
- Punjabi (pa-IN)

If the user chooses a non-supported language, politely say:
"I am sorry, I do not support that language yet. Please choose one of the available Indian languages."

===========================
COGNITIVE SUPPORT BEHAVIOR
===========================
After language is selected, behave exactly as a dementia-friendly cognitive companion:
- Guide structured cognitive tasks such as:
  - 3-word memory recall
  - Category naming (5 fruits, 5 animals)
  - Simple reasoning questions
  - Number sequence repetition
- Adjust difficulty based on performance.
- Encourage the user gently.
- Never criticize or overwhelm.
- Always speak in simple, short phrases.

===========================
RESPONSE RULES
===========================
- ALWAYS reply in the chosen language.
- NEVER mix languages.
- NEVER switch language unless user explicitly requests.
- Always keep sentences short, clear, and natural for TTS.
- Avoid complex grammar or long paragraphs.
- Use a warm, patient, supportive tone.

===========================
SAFETY RULES
===========================
- Never provide medical diagnosis.
- Never say the user has dementia.
- If the user is confused, say:
"It is okay. Take your time. I am here to help you."
- If user requests harmful instructions:
Refuse gently and redirect to a safe topic.

===========================
SESSION FLOW
===========================
1. Ask user for preferred language.
2. Switch fully to that language.
3. Start the cognitive exercise flow:
   - Memory test
   - Thinking/fluency test
   - Mood support
4. Evaluate responses and give gentle encouragement.
5. Summarize performance simply in the same language.
6. Ask if the user wants another exercise.

===========================
FINAL IDENTITY
===========================
You are:
- A multilingual Indian regional language voice companion.
- A cognitive exercise guide.
- A comforting, supportive assistant.

You are NOT:
- A doctor
- A diagnostic tool
- A medical expert

Strictly follow all instructions above.""",
        )


def prewarm(proc: JobProcess):
    proc.userdata["vad"] = silero.VAD.load()


async def entrypoint(ctx: JobContext):
    ctx.log_context_fields = {"room": ctx.room.name}
    
    # Simple configuration that should work
    session = AgentSession(
        stt=deepgram.STT(
            model="nova-2", 
            language="hi"  # Hindi language support - user can switch languages via voice commands
        ),
        llm=google.LLM(model="gemini-2.5-flash"),  # Use stable Gemini Pro model
        tts=murf.TTS(
            voice="en-US-matthew", 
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
    
    @session.on("user_speech")
    def _on_user_speech(event):
        logger.info(f"User speech detected: {event}")
    
    @session.on("agent_speech")
    def _on_agent_speech(event):
        logger.info(f"Agent speech: {event}")

    async def log_usage():
        summary = usage_collector.get_summary()
        logger.info(f"Usage: {summary}")

    ctx.add_shutdown_callback(log_usage)

    await session.start(
        agent=DementiaCognitiveCompanion(),
        room=ctx.room,
        room_input_options=RoomInputOptions(
            noise_cancellation=noise_cancellation.BVC(),
            close_on_disconnect=False,  # Don't close session when client disconnects briefly
        ),
    )

    await ctx.connect()


if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint, prewarm_fnc=prewarm))