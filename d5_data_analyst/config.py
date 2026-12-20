from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
OLLAMA_BASE_URL = "http://localhost:11434"
MODEL_NAME = "qwen2.5:1.5b"
DATA_FOLDER = BASE_DIR / "data"
OUTPUT_FOLDER = BASE_DIR / "outputs"
CHART_FOLDER = OUTPUT_FOLDER / "charts"
CLEANED_FOLDER = OUTPUT_FOLDER / "cleaned"

MAX_AGENT_STEPS = 8
MAX_HISTORY_MESSAGES = 10
MAX_DATASET_ROWS = 100000
MAX_PREVIEW_ROWS = 10

for folder in [
    DATA_FOLDER,
    OUTPUT_FOLDER,
    CHART_FOLDER,
    CLEANED_FOLDER
]:
    folder.mkdir(parents=True, exist_ok=True)