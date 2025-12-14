#!/usr/bin/env python3
"""
Start the Session API server
"""
import uvicorn
import logging
from src.session_api import app

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

if __name__ == "__main__":
    print("🚀 Starting Cognitive Companion Session API...")
    print("📡 API will be available at: http://localhost:8001")
    print("📖 API docs will be available at: http://localhost:8001/docs")
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8001,
        reload=True,
        log_level="info"
    )