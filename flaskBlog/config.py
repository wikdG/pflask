import os
from pathlib import Path

from dotenv import load_dotenv

APP_DIR = Path(__file__).resolve().parent
load_dotenv(APP_DIR / ".env")


CLIENT_FILE = APP_DIR / "creds.json"
_FILE_ = APP_DIR / "file.extension"


"""If env vars are needed"""
#ID_ = os.getenv("env_ID", "").strip()
def get_id_1():
    id_1 = os.getenv("env_id_1", "").strip()
    if not id_1:
        raise SystemExit("Set id_1 in the environment or in '.env'.")
    return id_1
