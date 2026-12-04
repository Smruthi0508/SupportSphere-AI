
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

APP_NAME = os.getenv("APP_NAME", "SupportSphere AI")
DEBUG = os.getenv("DEBUG", "True").lower() == "true"

# AI model configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

# ChromaDB configuration
CHROMA_DB_PATH = os.getenv(
    "CHROMA_DB_PATH",
    "./data/chroma_db"
)

# Email configuration
SMTP_HOST = os.getenv("SMTP_HOST", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
SMTP_EMAIL = os.getenv("SMTP_EMAIL")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD")
N8N_WEBHOOK_URL = os.getenv("N8N_WEBHOOK_URL")