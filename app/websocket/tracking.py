import json                                                         # JSON serialization and deserialization
from datetime import datetime, timezone                              # Date and time handling with timezone awareness
from typing import Dict, List                                        # Type hinting for complex data structures
from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Depends # FastAPI utilities for WebSockets and dependencies
from sqlalchemy.ext.asyncio import AsyncSession                        # Asynchronous database session for SQLAlchemy
from sqlalchemy.future import select                                   # SQLAlchemy 2.0 style selection queries

from app.db.session import SessionLocal                                # Local database session factory
from app.models.boat import Boat, BoatStatus                           # Boat model and status enums
from app.models.gps import GPSLog                                      # GPS logging model

router = APIRouter()

class ConnectionManager:
    def __init__(self):
        # boat_id -> list of websockets
        self.active_connections: Dict[int, List[WebSocket]] = {}

    async def connect(self, ws: WebSocket, boat_id: int):
        await ws.accept()
        if boat_id not in self.active_connections:
            self.active_connections[boat_id] = []
        self.active_connections[boat_id].append(ws)

    def disconnect(self, ws: WebSocket, boat_id: int):
        if boat_id in self.active_connections:
            self.active_connections[boat_id].remove(ws)
            if not self.active_connections[boat_id]:
                del self.active_connections[boat_id]

    async def broadcast(self, boat_id: int, message: dict):
        if boat_id in self.active_connections:
            for connection in self.active_connections[boat_id]:
                await connection.send_json(message)

manager = ConnectionManager()

@router.websocket("/{boat_id}")
async def track_boat(websocket: WebSocket, boat_id: int):
    # Verify boat exists before accepting connection depending on requirements, but
    # for simplicity, we first accept and then handle messages.
    await manager.connect(websocket, boat_id)
    try:
        while True:
            data = await websocket.receive_text()
            try:
                payload = json.loads(data)
                lat = payload.get("latitude")
                lon = payload.get("longitude")
                
                if lat is not None and lon is not None:
                    # Save to database
                    async with SessionLocal() as db:
                        stmt = select(Boat).where(Boat.id == boat_id)
                        result = await db.execute(stmt)
                        boat = result.scalars().first()
                        
                        if boat and boat.status == BoatStatus.approved:
                            # Update current location
                            boat.current_lat = lat
                            boat.current_long = lon
                            
                            # Insert GPS Log
                            log = GPSLog(
                                boat_id=boat_id, 
                                latitude=lat, 
                                longitude=lon, 
                                timestamp=datetime.now(timezone.utc)
                            )
                            db.add(boat)
                            db.add(log)
                            await db.commit()
                            
                            # Broadcast to all users tracking this boat
                            broadcast_payload = {
                                "boat_id": boat_id,
                                "latitude": lat,
                                "longitude": lon,
                                "timestamp": log.timestamp.isoformat()
                            }
                            await manager.broadcast(boat_id, broadcast_payload)
            except json.JSONDecodeError:
                await websocket.send_text("Invalid payload format")
                
    except WebSocketDisconnect:
        manager.disconnect(websocket, boat_id)
