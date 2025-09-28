from fastapi import APIRouter, Body, Query, HTTPException
from datetime import datetime, timezone
from ..db import db
from ..models import serialize_message, MessageIn, MessageOut
from bson import ObjectId, errors as bson_errors


router = APIRouter()

@router.get("/rooms/{room}/messages")
async def get_messages(
    room: str, limit: int = Query(20, ge=1, le=100), before_id: str | None = Query(None)
):
    query = {"room": room}
    if before_id:
        try:
            query["_id"] = {"$lt": ObjectId(before_id)}
        except bson_errors.InvalidId:
            raise HTTPException(status_code=400, detail="Invalid before_id")

    cursor = db()["messages"].find(query).sort("_id", -1).limit(limit)
    docs = [serialize_message(d) async for d in cursor]
    docs.reverse()
    next_cursor = docs[0]["_id"] if docs else None
    return {"items": docs, "next_cursor": next_cursor}


@router.post("/rooms/{room}/messages", status_code=201)
async def post_message(
    room: str,
    msg_in: MessageIn,
):
    if not msg_in.content.strip():
        raise HTTPException(status_code=400, detail="conteudo da mensagem não pode ser vazio")
    doc = {
        "room": room,
        "username": msg_in.username[:50],
        "content": msg_in.content[:1000],
        "created_at": datetime.now(timezone.utc),
    }
    res = await db()["messages"].insert_one(doc)
    doc["_id"] = res.inserted_id
    return serialize_message(doc)