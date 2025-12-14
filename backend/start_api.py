#!/usr/bin/env python3
"""
Start the Simple Session API
"""
import subprocess
import sys
import os

def main():
    print("🚀 Starting Cognitive Companion Session API...")
    
    # Change to backend directory
    backend_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(backend_dir)
    
    try:
        # Start the API server
        subprocess.run([
            sys.executable, "simple_session_api.py"
        ], check=True)
    except KeyboardInterrupt:
        print("\n👋 Session API stopped by user")
    except Exception as e:
        print(f"❌ Error starting API: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())