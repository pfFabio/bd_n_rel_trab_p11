from datetime import datetime, timezone
from pydantic import BaseModel, Field

class MessageIn(BaseModel):
    username: str = Field(..., max_length=50, description="Nome do usuário")
    content: str = Field(..., min_length=1, max_length=1000, description="Conteúdo da mensagem")

class MessageOut(BaseModel):
    id: str = Field(..., alias="_id")
    room: str
    username: str
    content: str
    created_at: datetime

    class Config:
        orm_mode = True
        allow_population_by_field_name = True




def serialize_message(doc: dict) -> MessageOut:
    """
       
    Converte um documento do MongoDB para o modelo MessageOut.

    Args:
        doc (dict): Documento retornado do MongoDB.

    Returns:
        MessageOut: Instância do modelo de saída serializado.
    
    """
    return MessageOut(
        _id=str(doc.get("_id")),
        room=doc.get("room"),
        username=doc.get("username"),
        content=doc.get("content"),
        created_at=doc.get("created_at"),
    )
