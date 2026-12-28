from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path


ENV_FILE = Path(__file__).resolve().parent.parent / ".env"

class settings(BaseSettings):
    APP_NAME:str
    APP_VERSION:str
    OPENAI_API_KEY:str
    File_Allowed_Types:list
    File_Max_Size:int
    File_Default_Chunk_Size:int
    MONGODB_URL:str
    MONGODB_DATABASE:str

    model_config = SettingsConfigDict(env_file=ENV_FILE, extra="ignore")


def get_settings():
    return settings()