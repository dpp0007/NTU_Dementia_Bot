#!/usr/bin/env python3
"""
LiveKit Bridge - Connects Flutter app to LiveKit Agent
Provides WebSocket endpoints for real-time voice communication
"""
import asyncio
import json
import logging
import uuid
import os
from datetime import datetime
from typing import Dict, Any, Optional
from fastapi import FastAPI, WebSocket, WebSocketDisconnect, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
from livekit import api, rtc
from livekit.api import AccessToken, VideoGrants
from dotenv import load_dotenv

# Load environment variables
load_dotenv(".env.local")

logger = logging.getLogger("livekit_bridge")

# Initialize FastAPI app
app = FastAPI(title="Cognitive Companion LiveKit Bridge", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# LiveKit configuration
LIVEKIT_URL = os.getenv("LIVEKIT_URL", "ws://localhost:7880")
LIVEKIT_API_KEY = os.getenv("LIVEKIT_API_KEY", "devkey")
LIVEKIT_API_SECRET = os.getenv("LIVEKIT_API_SECRET", "secret")

# Global state
active_connections: Dict[str, WebSocket] = {}
active_rooms: Dict[str, Dict[str, Any]] = {}

class VoiceSession(BaseModel):
    session_id: str
    user_id: str
    language: str = "en"

class VoiceMessage(BaseModel):
    text: str
    language: Optional[str] = None

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "livekit_bridge",
        "active_connections": len(active_connections),
        "active_rooms": len(active_rooms),
        "livekit_url": LIVEKIT_URL
    }

@app.post("/session/create")
async def create_session(session: VoiceSession):
    """Create a new LiveKit session and return connection details"""
    try:
        # Generate room name
        room_name = f"cognitive_session_{session.session_id}"
        
        # Create access token for the user
        token = AccessToken(LIVEKIT_API_KEY, LIVEKIT_API_SECRET)
        token.with_identity(session.user_id)
        token.with_name(f"User {session.user_id}")
        token.with_grants(VideoGrants(
            room_join=True,
            room=room_name,
            can_publish=True,
            can_subscribe=True,
        ))
        
        # Store room info
        active_rooms[session.session_id] = {
            "room_name": room_name,
            "user_id": session.user_id,
            "language": session.language,
            "created_at": datetime.now().isoformat(),
            "status": "created"
        }
        
        return {
            "success": True,
            "session_id": session.session_id,
            "room_name": room_name,
            "livekit_url": LIVEKIT_URL,
            "access_token": token.to_jwt(),
            "user_id": session.user_id
        }
        
    except Exception as e:
        logger.error(f"Failed to create session: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to create session: {e}")

@app.websocket("/ws/{session_id}")
async def websocket_endpoint(websocket: WebSocket, session_id: str):
    """WebSocket endpoint for real-time communication with Flutter"""
    await websocket.accept()
    active_connections[session_id] = websocket
    
    logger.info(f"WebSocket connected: {session_id}")
    
    try:
        # Send initial connection confirmation
        await websocket.send_json({
            "type": "connected",
            "data": {
                "session_id": session_id,
                "timestamp": datetime.now().isoformat()
            }
        })
        
        while True:
            # Receive message from Flutter
            data = await websocket.receive_json()
            await handle_websocket_message(session_id, data)
            
    except WebSocketDisconnect:
        logger.info(f"WebSocket disconnected: {session_id}")
    except Exception as e:
        logger.error(f"WebSocket error for {session_id}: {e}")
    finally:
        # Clean up
        if session_id in active_connections:
            del active_connections[session_id]

async def handle_websocket_message(session_id: str, data: Dict[str, Any]):
    """Handle incoming WebSocket messages from Flutter"""
    message_type = data.get("type")
    payload = data.get("data", {})
    
    if message_type == "join_room":
        await handle_join_room(session_id, payload)
    elif message_type == "leave_room":
        await handle_leave_room(session_id, payload)
    elif message_type == "voice_command":
        await handle_voice_command(session_id, payload)
    elif message_type == "ping":
        await send_to_session(session_id, {"type": "pong", "data": {}})

async def handle_join_room(session_id: str, payload: Dict[str, Any]):
    """Handle room join request"""
    try:
        room_info = active_rooms.get(session_id)
        if not room_info:
            await send_to_session(session_id, {
                "type": "error",
                "data": {"message": "Session not found"}
            })
            return
        
        # Update room status
        room_info["status"] = "joined"
        
        # Send room joined confirmation
        await send_to_session(session_id, {
            "type": "room_joined",
            "data": {
                "room_name": room_info["room_name"],
                "user_id": room_info["user_id"],
                "language": room_info["language"]
            }
        })
        
        logger.info(f"User joined room: {room_info['room_name']}")
        
    except Exception as e:
        logger.error(f"Error joining room: {e}")
        await send_to_session(session_id, {
            "type": "error",
            "data": {"message": "Failed to join room"}
        })

async def handle_leave_room(session_id: str, payload: Dict[str, Any]):
    """Handle room leave request"""
    try:
        room_info = active_rooms.get(session_id)
        if room_info:
            room_info["status"] = "left"
            
        await send_to_session(session_id, {
            "type": "room_left",
            "data": {"session_id": session_id}
        })
        
        logger.info(f"User left room: {session_id}")
        
    except Exception as e:
        logger.error(f"Error leaving room: {e}")

async def handle_voice_command(session_id: str, payload: Dict[str, Any]):
    """Handle voice-related commands"""
    command = payload.get("command")
    
    if command == "start_listening":
        await send_to_session(session_id, {
            "type": "voice_state",
            "data": {"state": "listening"}
        })
    elif command == "stop_listening":
        await send_to_session(session_id, {
            "type": "voice_state",
            "data": {"state": "idle"}
        })
    elif command == "mute":
        await send_to_session(session_id, {
            "type": "voice_state",
            "data": {"state": "muted"}
        })
    elif command == "unmute":
        await send_to_session(session_id, {
            "type": "voice_state",
            "data": {"state": "idle"}
        })

async def send_to_session(session_id: str, message: Dict[str, Any]):
    """Send message to specific session"""
    if session_id in active_connections:
        try:
            await active_connections[session_id].send_json(message)
        except Exception as e:
            logger.error(f"Failed to send message to {session_id}: {e}")

@app.get("/session/{session_id}/status")
async def get_session_status(session_id: str):
    """Get session status"""
    room_info = active_rooms.get(session_id)
    if not room_info:
        raise HTTPException(status_code=404, detail="Session not found")
    
    return {
        "session_id": session_id,
        "status": room_info["status"],
        "room_name": room_info["room_name"],
        "user_id": room_info["user_id"],
        "language": room_info["language"],
        "created_at": room_info["created_at"],
        "connected": session_id in active_connections
    }

@app.delete("/session/{session_id}")
async def delete_session(session_id: str):
    """Delete session and clean up resources"""
    try:
        # Remove from active rooms
        if session_id in active_rooms:
            del active_rooms[session_id]
        
        # Close WebSocket connection if active
        if session_id in active_connections:
            await active_connections[session_id].close()
            del active_connections[session_id]
        
        return {"success": True, "message": "Session deleted"}
        
    except Exception as e:
        logger.error(f"Error deleting session: {e}")
        raise HTTPException(status_code=500, detail="Failed to delete session")

@app.get("/sessions")
async def list_sessions():
    """List all active sessions"""
    return {
        "active_connections": len(active_connections),
        "active_rooms": len(active_rooms),
        "sessions": list(active_rooms.values())
    }

if __name__ == "__main__":
    print("🌉 Starting LiveKit Bridge Service...")
    print(f"📡 LiveKit URL: {LIVEKIT_URL}")
    print("🔗 HTTP API: http://localhost:8001")
    print("📡 WebSocket: ws://localhost:8001/ws/{session_id}")
    print("📖 Docs: http://localhost:8001/docs")
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8001,
        log_level="info"
    )