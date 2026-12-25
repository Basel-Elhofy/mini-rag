from pydantic_settings import BaseSettings, SettingsConfigDict

class settings(BaseSettings):
    APP_NAME:str
    APP_VERSION:str
    OPENAI_API_KEY:str
    File_Allowed_Types:list
    File_Max_Size:int
    File_Default_Chunk_Size:int

    class Config:
        env_file=".env"
def get_settings():
    return settings()