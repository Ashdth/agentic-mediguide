from dotenv import load_dotenv
import os

load_dotenv()


class Settings:
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    GOOGLE_MAPS_API_KEY = os.getenv("GOOGLE_MAPS_API_KEY")

    DATABASE_URL = os.getenv("DATABASE_URL")
    MONGO_URI = os.getenv("MONGO_URI")

    SECRET_KEY = os.getenv("SECRET_KEY")


settings = Settings()