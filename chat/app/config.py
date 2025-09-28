from pathlib import Path
import os
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(dotenv_path=ROOT / ".env")


MONGO_URL = os.getenv("MONGO_URL", "mongodb+srv://pfabio:1234@cluster0.ibxjgjm.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0")
MONGO_DB = os.getenv("MONGO_DB", "chatdb")
