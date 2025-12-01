import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    def __init__(self) -> None:
        self.groq_api_key = os.getenv("GROQ_API_KEY")
        self.mistral_api_key = os.getenv("MISTRAL_API_KEY")
        self.env = os.getenv("ENV", "local")

        if not self.groq_api_key:
            raise RuntimeError("GROQ_API_KEY manquant dans .env")
        if not self.mistral_api_key:
            raise RuntimeError("MISTRAL_API_KEY manquant dans .env")

settings = Settings()
