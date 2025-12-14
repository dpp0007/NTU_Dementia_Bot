#!/usr/bin/env python3
"""
Start LiveKit Agent with proper environment setup
"""
import os
import sys
import subprocess
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
env_file = Path(__file__).parent / ".env.local"
load_dotenv(env_file)

# Get LiveKit configuration
livekit_url = os.getenv("LIVEKIT_URL")
livekit_api_key = os.getenv("LIVEKIT_API_KEY")
livekit_api_secret = os.getenv("LIVEKIT_API_SECRET")

if not all([livekit_url, livekit_api_key, livekit_api_secret]):
    print("❌ Missing LiveKit configuration in .env.local")
    print("Required: LIVEKIT_URL, LIVEKIT_API_KEY, LIVEKIT_API_SECRET")
    sys.exit(1)

print("🚀 Starting LiveKit Agent with environment configuration...")
print(f"📡 LiveKit URL: {livekit_url}")
print(f"🔑 API Key: {livekit_api_key[:10]}...")

# Set environment variables for the subprocess
env = os.environ.copy()
env.update({
    "LIVEKIT_URL": livekit_url,
    "LIVEKIT_API_KEY": livekit_api_key,
    "LIVEKIT_API_SECRET": livekit_api_secret
})

# Run the agent
cmd = [sys.executable, "run_agent.py", "dev"]

try:
    subprocess.run(cmd, env=env, cwd=Path(__file__).parent)
except KeyboardInterrupt:
    print("\n🛑 Agent stopped")
except Exception as e:
    print(f"❌ Error running agent: {e}")
    sys.exit(1)