import os
from dotenv import load_dotenv

load_dotenv()

# Backend URL
BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8080")

# Endpoint za scraping
SCRAPING_ENDPOINT = f"{BACKEND_URL}/api/bot/scraping"

# Batch size
BATCH_SIZE = 50