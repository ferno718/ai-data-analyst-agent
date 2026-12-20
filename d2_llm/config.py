
import os
from dotenv import load_dotenv

# Load settings from the .env file.
load_dotenv()

# Application configuration.
MODEL = os.getenv("MODEL", "qwen2.5:1.5b")

OLLAMA_URL = os.getenv(
    "OLLAMA_URL",
    "http://localhost:11434/api/chat"
)

TIMEOUT = int(os.getenv("TIMEOUT", "180"))

TEMPERATURE = float(os.getenv("TEMPERATURE", "0.2"))

MAX_OUTPUT_TOKENS = int(
    os.getenv("MAX_OUTPUT_TOKENS", "180")
)