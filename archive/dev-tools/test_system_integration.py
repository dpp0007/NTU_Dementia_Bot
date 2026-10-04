#!/usr/bin/env python3
import asyncio
import json
import sys
import os
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

async def test_cognitive_engine():

    print("Testing Cognitive Engine...")
    
    try:
        from cognitive_engine import CognitiveEngine
        
        engine = CognitiveEngine()
        
        # Test user input processing
        response, metadata = engine.process_user_input(
            user_id="test_user",
            room_name="test_room",
            user_input="Hello, I want to start in English"
        )
        
        print(f"✅ Cognitive Engine Response: {response[:100]}...")
        print(f"✅ Metadata: {metadata}")
        return True
        
    except Exception as e:
        print(f"❌ Cognitive Engine Error: {e}")
        return False

async def test_agent_imports():
    """Test agent imports"""
    print("🤖 Testing Agent Imports...")
    
    try:
        from agent import DementiaCognitiveCompanion
        
        agent = DementiaCognitiveCompanion()
        print("✅ Agent created successfully")
        
        # Test message processing
        response = await agent.process_user_message(
            user_id="test_user",
            room_name="test_room", 
            user_input="Hello"
        )
        
        print(f"✅ Agent Response: {response[:100]}...")
        return True
        
    except Exception as e:
        print(f"❌ Agent Import Error: {e}")
        return False

async def test_livekit_bridge():
    """Test LiveKit bridge"""
    print("🌉 Testing LiveKit Bridge...")
    
    try:
        import requests
        
        # Test health endpoint
        response = requests.get("http://localhost:8001/health", timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Bridge Health: {data}")
            return True
        else:
            print(f"❌ Bridge Health Check Failed: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Bridge Connection Error: {e}")
        return False

async def test_session_api():
    """Test session API"""
    print("📡 Testing Session API...")
    
    try:
        import requests
        
        # Test health endpoint
        response = requests.get("http://localhost:8000/health", timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Session API Health: {data}")
            return True
        else:
            print(f"❌ Session API Health Check Failed: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Session API Connection Error: {e}")
        return False

async def test_flutter_app():
    """Test Flutter app"""
    print("📱 Testing Flutter App...")
    
    try:
        import requests
        
        # Test Flutter web server
        response = requests.get("http://localhost:8080", timeout=5)
        
        if response.status_code == 200:
            print("✅ Flutter App is running")
            return True
        else:
            print(f"❌ Flutter App Error: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Flutter App Connection Error: {e}")
        return False

async def run_all_tests():
    """Run all integration tests"""
    print("🔍 Running System Integration Tests")
    print("="*50)
    
    tests = [
        ("Cognitive Engine", test_cognitive_engine),
        ("Agent Imports", test_agent_imports),
        ("LiveKit Bridge", test_livekit_bridge),
        ("Session API", test_session_api),
        ("Flutter App", test_flutter_app),
    ]
    
    results = {}
    
    for test_name, test_func in tests:
        print(f"\n📋 {test_name}:")
        try:
            result = await test_func()
            results[test_name] = result
        except Exception as e:
            print(f"❌ {test_name} Exception: {e}")
            results[test_name] = False
    
    # Print summary
    print("\n" + "="*50)
    print("📊 TEST RESULTS SUMMARY")
    print("="*50)
    
    passed = 0
    total = len(results)
    
    for test_name, result in results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name:20} {status}")
        if result:
            passed += 1
    
    print("="*50)
    print(f"Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! System is ready.")
        return True
    else:
        print("⚠️ Some tests failed. Check the errors above.")
        return False

if __name__ == "__main__":
    print("🧪 Cognitive Companion Integration Tests")
    print("========================================")
    
    try:
        result = asyncio.run(run_all_tests())
        sys.exit(0 if result else 1)
    except KeyboardInterrupt:
        print("\n🛑 Tests interrupted")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Test runner error: {e}")
        sys.exit(1)