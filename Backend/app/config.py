'''import os
from dotenv import load_dotenv
import urllib.parse as urlparse

load_dotenv()

NEON_URL = os.getenv('NEON_URL')

if not NEON_URL:
    raise Exception("NEON_URL not found in .env file")

url = urlparse.urlparse(NEON_URL)

DB_NAME = url.path[1:]
DB_USER = url.username
DB_PASS = url.password
DB_HOST = url.hostname
DB_PORT = url.port or 5432

# --- SSL required for Neon ---
DB_SSL_MODE = "require"

OLLAMA_API_KEY = os.getenv("OLLAMA_API_KEY")
OLLAMA_URL = os.getenv("OLLAMA_URL")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL")
NEON_URL = os.getenv("NEON_URL")


OLLAMA_URL = "https://api.ollama.ai/v1/chat/completions"
# OLLAMA_MODEL = "gpt-oss:120b-cloud"
#OLLAMA_URL = "http://localhost:11434/api/chat"
OLLAMA_MODEL = "gpt-oss:120b-cloud"
OLLAMA_API_KEY = os.getenv("a74359cf7b734026beb782e8eecd43ff.4C4PkhBr-ZFbyCz71wXTiHwY")  # set your Ollama API key

'''

import os
from dotenv import load_dotenv

load_dotenv()

NEON_URL = os.getenv("NEON_URL")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

JWT_SECRET = os.getenv("JWT_SECRET")
JWT_ALGO = os.getenv("JWT_ALGO", "HS256")
JWT_EXP_MINUTES = int(os.getenv("JWT_EXP_MINUTES", 60))

GROQ_MODEL = "llama-3.1-8b-instant"