import os
from dotenv import load_dotenv

load_dotenv()
print("API Key loaded:", os.getenv("OPENAI_API_KEY") is not None)
