#!/usr/bin/env python3
"""
Complete System Startup Script
Starts all required services for the Cognitive Companion system
"""
import asyncio
import subprocess
import sys
import os
import time
import logging
from pathlib import Path

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger("system_startup")

class SystemManager:
    def __init__(self):
        self.processes = {}
        self.backend_dir = Path(__file__).parent
        self.project_root = self.backend_dir.parent
        
    def start_livekit_server(self):
        """Start LiveKit server (if not already running)"""
        try:
            logger.info("🎥 Starting LiveKit server...")
            
            # Check if LiveKit is already running
            try:
                import requests
                response = requests.get("http://localhost:7880", timeout=2)
                logger.info("✅ LiveKit server already running")
                return True
            except:
                pass
            
            # Start LiveKit server with dev config
            livekit_cmd = [
                "livekit-server",
                "--dev",
                "--bind", "0.0.0.0",
                "--port", "7880"
            ]
            
            process = subprocess.Popen(
                livekit_cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                cwd=self.backend_dir
            )
            
            self.processes['livekit'] = process
            
            # Wait for LiveKit to start
            time.sleep(3)
            
            logger.info("✅ LiveKit server started on port 7880")
            return True
            
        except Exception as e:
            logger.error(f"❌ Failed to start LiveKit server: {e}")
            logger.info("💡 Install LiveKit server: https://docs.livekit.io/realtime/server/installation/")
            return False
    
    def start_livekit_bridge(self):
        """Start LiveKit Bridge service"""
        try:
            logger.info("🌉 Starting LiveKit Bridge...")
            
            bridge_cmd = [
                sys.executable, "-m", "uvicorn",
                "src.livekit_bridge:app",
                "--host", "0.0.0.0",
                "--port", "8001",
                "--reload"
            ]
            
            process = subprocess.Popen(
                bridge_cmd,
                cwd=self.backend_dir,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE
            )
            
            self.processes['bridge'] = process
            time.sleep(2)
            
            logger.info("✅ LiveKit Bridge started on port 8001")
            return True
            
        except Exception as e:
            logger.error(f"❌ Failed to start LiveKit Bridge: {e}")
            return False
    
    def start_session_api(self):
        """Start Session API service"""
        try:
            logger.info("📡 Starting Session API...")
            
            api_cmd = [
                sys.executable, "-m", "uvicorn",
                "simple_session_api:app",
                "--host", "0.0.0.0",
                "--port", "8000",
                "--reload"
            ]
            
            process = subprocess.Popen(
                api_cmd,
                cwd=self.backend_dir,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE
            )
            
            self.processes['session_api'] = process
            time.sleep(2)
            
            logger.info("✅ Session API started on port 8000")
            return True
            
        except Exception as e:
            logger.error(f"❌ Failed to start Session API: {e}")
            return False
    
    def start_livekit_agent(self):
        """Start LiveKit Agent"""
        try:
            logger.info("🤖 Starting LiveKit Agent...")
            
            agent_cmd = [sys.executable, "run_agent.py", "dev"]
            
            process = subprocess.Popen(
                agent_cmd,
                cwd=self.backend_dir,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE
            )
            
            self.processes['agent'] = process
            time.sleep(3)
            
            logger.info("✅ LiveKit Agent started")
            return True
            
        except Exception as e:
            logger.error(f"❌ Failed to start LiveKit Agent: {e}")
            return False
    
    def start_flutter_app(self):
        """Start Flutter web app"""
        try:
            logger.info("📱 Starting Flutter web app...")
            
            flutter_dir = self.project_root / "flutter_app"
            
            # Get dependencies first
            get_deps_cmd = ["flutter", "pub", "get"]
            subprocess.run(get_deps_cmd, cwd=flutter_dir, check=True)
            
            # Start Flutter web
            flutter_cmd = ["flutter", "run", "-d", "web-server", "--web-port", "8080"]
            
            process = subprocess.Popen(
                flutter_cmd,
                cwd=flutter_dir,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE
            )
            
            self.processes['flutter'] = process
            time.sleep(5)
            
            logger.info("✅ Flutter app started on http://localhost:8080")
            return True
            
        except Exception as e:
            logger.error(f"❌ Failed to start Flutter app: {e}")
            logger.info("💡 Make sure Flutter is installed: https://flutter.dev/docs/get-started/install")
            return False
    
    def check_dependencies(self):
        """Check if all required dependencies are available"""
        logger.info("🔍 Checking dependencies...")
        
        # Check Python dependencies
        required_packages = [
            "livekit", "fastapi", "uvicorn", "python-dotenv",
            "google-generativeai", "deepgram-sdk", "requests"
        ]
        
        missing_packages = []
        for package in required_packages:
            try:
                __import__(package.replace("-", "_"))
            except ImportError:
                missing_packages.append(package)
        
        if missing_packages:
            logger.error(f"❌ Missing Python packages: {missing_packages}")
            logger.info("💡 Install with: uv add " + " ".join(missing_packages))
            return False
        
        # Check Flutter
        try:
            result = subprocess.run(["flutter", "--version"], capture_output=True, text=True)
            if result.returncode != 0:
                logger.error("❌ Flutter not found")
                return False
        except FileNotFoundError:
            logger.error("❌ Flutter not installed")
            return False
        
        # Check LiveKit server
        try:
            result = subprocess.run(["livekit-server", "--help"], capture_output=True, text=True)
            if result.returncode != 0:
                logger.warning("⚠️ LiveKit server not found (will try to start anyway)")
        except FileNotFoundError:
            logger.warning("⚠️ LiveKit server not installed")
        
        logger.info("✅ Dependencies check completed")
        return True
    
    def start_all_services(self):
        """Start all services in the correct order"""
        logger.info("🚀 Starting Cognitive Companion System...")
        
        if not self.check_dependencies():
            logger.error("❌ Dependency check failed")
            return False
        
        services = [
            ("LiveKit Server", self.start_livekit_server),
            ("LiveKit Bridge", self.start_livekit_bridge),
            ("Session API", self.start_session_api),
            ("LiveKit Agent", self.start_livekit_agent),
            ("Flutter App", self.start_flutter_app),
        ]
        
        for service_name, start_func in services:
            logger.info(f"Starting {service_name}...")
            if not start_func():
                logger.error(f"❌ Failed to start {service_name}")
                return False
            time.sleep(1)
        
        self.print_system_status()
        return True
    
    def print_system_status(self):
        """Print system status and URLs"""
        logger.info("🎉 System startup completed!")
        print("\n" + "="*60)
        print("🧠 COGNITIVE COMPANION SYSTEM - READY")
        print("="*60)
        print("📱 Flutter App:        http://localhost:8080")
        print("🌉 LiveKit Bridge:     http://localhost:8001")
        print("📡 Session API:        http://localhost:8000")
        print("🎥 LiveKit Server:     http://localhost:7880")
        print("🤖 LiveKit Agent:      Running")
        print("="*60)
        print("📖 API Docs:")
        print("   Bridge API:         http://localhost:8001/docs")
        print("   Session API:        http://localhost:8000/docs")
        print("="*60)
        print("💡 Usage:")
        print("   1. Open Flutter app: http://localhost:8080")
        print("   2. Select your language")
        print("   3. Start voice session")
        print("   4. Speak with the Cognitive Companion!")
        print("="*60)
        print("⚠️  Press Ctrl+C to stop all services")
        print()
    
    def stop_all_services(self):
        """Stop all running services"""
        logger.info("🛑 Stopping all services...")
        
        for service_name, process in self.processes.items():
            try:
                logger.info(f"Stopping {service_name}...")
                process.terminate()
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                logger.warning(f"Force killing {service_name}...")
                process.kill()
            except Exception as e:
                logger.error(f"Error stopping {service_name}: {e}")
        
        logger.info("✅ All services stopped")
    
    def run(self):
        """Main run method"""
        try:
            if self.start_all_services():
                # Keep running until interrupted
                while True:
                    time.sleep(1)
            else:
                logger.error("❌ System startup failed")
                sys.exit(1)
                
        except KeyboardInterrupt:
            logger.info("\n🛑 Shutdown signal received...")
            self.stop_all_services()
        except Exception as e:
            logger.error(f"❌ System error: {e}")
            self.stop_all_services()
            sys.exit(1)

if __name__ == "__main__":
    print("🧠 Cognitive Companion System Startup")
    print("=====================================")
    
    manager = SystemManager()
    manager.run()