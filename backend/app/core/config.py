from pydantic_settings import BaseSettings


class Settings(BaseSettings):

    DATABRICKS_HOST: str

    DATABRICKS_TOKEN: str

    CATALOG: str

    SCHEMA: str

    VOLUME: str

    class Config:
        env_file = ".env"


settings = Settings()