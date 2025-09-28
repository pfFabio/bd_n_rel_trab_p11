from typing import Dict, Set
from fastapi import WebSocket

# --- WebSocket room manager ---
class WSManager:
    def __init__(self):
        """
        Inicializa o gerenciador de conexões WebSocket por sala.
        """
        self.rooms: Dict[str, Set[WebSocket]] = {}

    async def connect(self, room: str, ws: WebSocket):
        """
        Adiciona uma conexão WebSocket à sala especificada.

        Args:
            room (str): Nome da sala.
            ws (WebSocket): Conexão WebSocket.
        """
        await ws.accept()
        self.rooms.setdefault(room, set()).add(ws)

    def disconnect(self, room: str, ws: WebSocket):
        """
        Remove uma conexão WebSocket da sala especificada.

        Args:
            room (str): Nome da sala.
            ws (WebSocket): Conexão WebSocket.
        """
        conns = self.rooms.get(room)
        if conns and ws in conns:
            conns.remove(ws)
            if not conns:
                self.rooms.pop(room, None)

    async def broadcast(self, room: str, payload: dict):
        """
        Envia uma mensagem para todos os clientes conectados na sala.

        Args:
            room (str): Nome da sala.
            payload (dict): Dados a serem enviados.
        """
        for ws in list(self.rooms.get(room, [])):
            try:
                await ws.send_json(payload)
            except Exception:
                self.disconnect(room, ws)
