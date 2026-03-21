from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str
    congress_api_key: str = ""
    openai_api_key: str = ""

    class Config:
        env_file: str = ".env"
        env_file_encoding: str = "utf-8"
        case_sensitive: bool = False

settings: Settings = Settings()
