import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

@dataclass(frozen=True)
class Settings:
    llama_base_url: str = os.getenv("LLAMA_BASE_URL", "http://localhost:11434").rstrip("/")
    llama_model: str = os.getenv("LLAMA_MODEL", "llama3.1:8b")
    llama_timeout_sec: int = int(os.getenv("LLAMA_TIMEOUT_SEC", "120"))

SETTINGS = Settings()
