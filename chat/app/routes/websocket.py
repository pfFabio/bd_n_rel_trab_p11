from fastapi import WebSocket, WebSocketDisconnect
from datetime import datetime, timezone
from ..db import db
from ..models import serialize_message, MessageIn, MessageOut
from ..ws_manager import WSManager

manager = WSManager()


async def ws_room(ws: WebSocket, room: str):
    await manager.connect(room, ws)
    try:
        # histórico inicial
        cursor = db()["messages"].find({"room": room}).sort("_id", -1).limit(20)
        items = [serialize_message(d) async for d in cursor]
        items.reverse()
        items_dict = [
            {**item.dict(by_alias=True), "created_at": item.created_at.isoformat()}
            for item in items
        ]   


        await ws.send_json({"type": "history", "items": items_dict})

        while True:
            payload = await ws.receive_json()
            msg_in = MessageIn(**payload)
            doc = {
                "room": room,
                "username": msg_in.username,
                "content": msg_in.content,
                "created_at": datetime.now(timezone.utc),
            }
            res = await db()["messages"].insert_one(doc)
            doc["_id"] = res.inserted_id
            msg_out = serialize_message(doc)
            await manager.broadcast(room,{
                "type": "message",
                "item": {**msg_out.dict(by_alias=True), "created_at": msg_out.created_at.isoformat()}
            })
    except WebSocketDisconnect:
        manager.disconnect(room, ws)