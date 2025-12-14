#!/usr/bin/env python3
"""
Simple Agent Test - Test agent without relative imports
"""
import sys
import os
from pathlib import Path

# Add src to path and change directory
backend_dir = Path(__file__).parent
src_dir = backend_dir / "src"
sys.path.insert(0, str(src_dir))

# Change to src directory to avoid relative import issues
original_cwd = os.getcwd()
os.chdir(src_dir)

try:
    print("🤖 Testing Agent Import...")
    
    # Import agent components
    from agent import DementiaCognitiveCompanion
    print("✅ Agent class imported successfully")
    
    # Create agent instance
    agent = DementiaCognitiveCompanion()
    print("✅ Agent instance created successfully")
    
    print("🎉 Agent test completed successfully!")
    
except Exception as e:
    print(f"❌ Agent test failed: {e}")
    import traceback
    traceback.print_exc()
    
finally:
    # Restore original directory
    os.chdir(original_cwd)