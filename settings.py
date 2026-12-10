from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    name_database: str = "database.db"
