#!/usr/bin/env python3
"""
Debug agent components to identify why it's not speaking
"""
import asyncio
import logging
import os
from dotenv import load_dotenv
from livekit.plugins import google, deepgram, murf

# Setup detailed logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger("debug_agent")

load_dotenv(".env.local")

async def debug_components():
    """Debug each component individually"""
    
    print("🔍 DEBUGGING AGENT COMPONENTS")
    print("=" * 50)
    
    # 1. Check environment variables
    print("\n1. Environment Variables:")
    google_key = os.getenv("GOOGLE_API_KEY")
    deepgram_key = os.getenv("DEEPGRAM_API_KEY") 
    murf_key = os.getenv("MURF_API_KEY")
    
    print(f"   Google API Key: {'✅ Set' if google_key else '❌ Missing'}")
    print(f"   Deepgram API Key: {'✅ Set' if deepgram_key else '❌ Missing'}")
    print(f"   Murf API Key: {'✅ Set' if murf_key else '❌ Missing'}")
    
    # 2. Test Google Gemini LLM
    print("\n2. Testing Google Gemini LLM:")
    try:
        gemini_llm = google.LLM(model="gemini-2.5-flash")
        print("   ✅ Gemini 2.5 Flash initialized")
    except Exception as e:
        print(f"   ❌ Gemini 2.5 Flash failed: {e}")
        try:
            gemini_llm = google.LLM(model="gemini-1.5-flash")
            print("   ✅ Gemini 1.5 Flash initialized (fallback)")
        except Exception as e2:
            print(f"   ❌ All Gemini models failed: {e2}")
            return False
    
    # 3. Test Deepgram STT
    print("\n3. Testing Deepgram STT:")
    try:
        stt = deepgram.STT(model="nova-3", language="multi")
        print("   ✅ Deepgram Nova-3 initialized")
    except Exception as e:
        print(f"   ❌ Deepgram failed: {e}")
        return False
    
    # 4. Test Murf TTS
    print("\n4. Testing Murf TTS:")
    try:
        tts = murf.TTS(voice="hi-IN-shweta", style="Conversation")
        print("   ✅ Murf TTS initialized")
    except Exception as e:
        print(f"   ❌ Murf TTS failed: {e}")
        return False
    
    print("\n✅ ALL COMPONENTS WORKING!")
    return True

if __name__ == "__main__":
    success = asyncio.run(debug_components())
    if success:
        print("\n🎉 All components are working. Issue might be in session setup or room connection.")
    else:
        print("\n❌ Found component issues. Fix these first.")