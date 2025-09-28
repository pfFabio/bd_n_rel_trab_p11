import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional
from dotenv import load_dotenv
from motor.motor_asyncio import AsyncIOMotorClient
from .config import MONGO_URL, MONGO_DB



_client: Optional[AsyncIOMotorClient] = None

def db():
    """
    Retorna a instância do banco de dados MongoDB.

    Inicializa o cliente MongoDB se ainda não estiver criado,
    usando as configurações do arquivo .env.

    Returns:
        motor.motor_asyncio.AsyncIOMotorDatabase: Instância do banco de dados.
    Raises:
        RuntimeError: Se MONGO_URL não estiver definido.
    """
    global _client
    if _client is None:
        if not MONGO_URL:
            raise RuntimeError("Defina MONGO_URL no .env (string do MongoDB Atlas).")
        _client = AsyncIOMotorClient(MONGO_URL)
    return _client[MONGO_DB]

