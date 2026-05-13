from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str='AXIS 3D System'
    database_url: str='sqlite:///./axis3d.db'
    storage_root: str='./app/storage'
    default_iva: float=0.16
    model_config = SettingsConfigDict(env_file='.env', extra='ignore')

settings = Settings()
